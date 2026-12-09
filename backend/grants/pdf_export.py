import json
import zipfile
from pathlib import Path
from typing import Any, Dict, List
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .grant_catalog import GRANT_CATALOG, PART1_FIELDS
from .models import GrantApplication


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "ISPPDTitle",
            parent=base["Heading1"],
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#1e3a8a"),
            spaceAfter=6,
        ),
        "subtitle": ParagraphStyle(
            "ISPPDSubtitle",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
            textColor=colors.HexColor("#334155"),
            spaceAfter=10,
        ),
        "section": ParagraphStyle(
            "ISPPDSection",
            parent=base["Heading2"],
            fontSize=11,
            leading=14,
            textColor=colors.white,
            backColor=colors.HexColor("#1e40af"),
            borderPadding=4,
            spaceBefore=10,
            spaceAfter=6,
        ),
        "label": ParagraphStyle(
            "ISPPDLabel",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13,
            fontName="Helvetica-Bold",
            textColor=colors.HexColor("#0f172a"),
        ),
        "body": ParagraphStyle(
            "ISPPDBody",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#1e293b"),
            spaceAfter=6,
        ),
    }


def _safe(val: Any) -> str:
    if val is None or val == "":
        return "-"
    return escape(str(val)).replace("\n", "<br/>")


def _append_part3_section(story: List[Any], st: Dict[str, ParagraphStyle], spec: Dict[str, Any], part3: Dict[str, Any], timeline: List[Dict[str, Any]]):
    story.append(Paragraph("Part III — Blinded Evaluation Information (No Identity / Place / Department)", st["section"]))
    for field in spec["part3_fields"]:
        story.append(Paragraph(escape(field["label"]), st["label"]))
        val = part3.get(field["name"])
        if field.get("type") == "checkbox":
            val = "Yes" if val else "No"
        story.append(Paragraph(_safe(val), st["body"]))

    if spec.get("has_timeline_gantt") and timeline:
        story.append(Paragraph("Project Timeline / Gantt Schedule", st["label"]))
        rows = [["Activity / Milestone", "Start Month", "End Month"]]
        for item in timeline:
            rows.append([
                str(item.get("task", "")),
                str(item.get("start_month", "")),
                str(item.get("end_month", "")),
            ])
        tbl = Table(rows, colWidths=[110 * mm, 30 * mm, 30 * mm])
        tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e2e8f0")),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#94a3b8")),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        story.append(tbl)
        story.append(Spacer(1, 6))


def generate_two_folder_pdfs(app: GrantApplication, export_root: Path) -> Dict[str, Path]:
    """
    Generate:
      1. Folder 1 PDF (Full signed application + enclosures list)
      2. Folder 2 PDF (Blinded Part III only — zero applicant/institution metadata)
      3. Combined 2-Folder ZIP archive ready for ISPPD submission
    """
    spec = GRANT_CATALOG[app.grant_type]
    part1 = json.loads(app.part1_json or "{}")
    part2 = json.loads(app.part2_json or "{}")
    part3 = json.loads(app.part3_json or "{}")
    timeline = json.loads(app.timeline_json or "[]")

    app_export_dir = export_root / app.application_number
    app_export_dir.mkdir(parents=True, exist_ok=True)

    folder1_pdf = app_export_dir / f"{app.application_number}_Folder1_Full_Application.pdf"
    folder2_pdf = app_export_dir / f"{app.application_number}_Folder2_Blinded_Part_III.pdf"
    zip_path = app_export_dir / f"{app.application_number}_ISPPD_2Folders.zip"

    st = _styles()

    # 1. Folder 1 Full Application PDF
    doc1 = SimpleDocTemplate(str(folder1_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    story1: List[Any] = [
        Paragraph(escape(spec["title"]), st["title"]),
        Paragraph(
            f"Application No: <b>{escape(app.application_number)}</b> | Status: <b>{escape(app.status)}</b> | "
            f"Grant Amount: Rs. {spec['amount_inr']:,} | Deadline: {escape(spec['deadline'])}",
            st["subtitle"],
        ),
        Paragraph("Part I — Personal Details", st["section"]),
    ]

    p1_rows = [[f["label"], str(part1.get(f["name"], "") or "-")] for f in PART1_FIELDS]
    p1_tbl = Table(p1_rows, colWidths=[58 * mm, 114 * mm])
    p1_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f8fafc")),
            ]
        )
    )
    story1.append(p1_tbl)
    story1.append(Spacer(1, 6))

    story1.append(Paragraph("Part II — Application Details", st["section"]))
    for field in spec["part2_fields"]:
        story1.append(Paragraph(escape(field["label"]), st["label"]))
        story1.append(Paragraph(_safe(part2.get(field["name"])), st["body"]))

    _append_part3_section(story1, st, spec, part3, timeline)

    story1.append(Paragraph("Enclosures Uploaded", st["section"]))
    if app.attachments:
        for idx, att in enumerate(app.attachments, start=1):
            story1.append(Paragraph(f"{idx}. {escape(att.attachment_label)} — <i>{escape(att.original_filename)}</i>", st["body"]))
    else:
        story1.append(Paragraph("No enclosures uploaded yet.", st["body"]))

    story1.append(Paragraph(escape(spec.get("terms_heading", "Terms and conditions of the grant:")), st["section"]))
    for term in spec.get("terms_and_conditions", []):
        story1.append(Paragraph(escape(term).replace("\n", "<br/>"), st["body"]))
    if spec.get("release_note"):
        story1.append(Paragraph(escape(spec["release_note"]), st["body"]))

    story1.append(Paragraph("Declaration & Countersign", st["section"]))
    decl_text = spec.get("declaration_text", "").replace(
        "{name}",
        str(part1.get("name") or app.pi_signature_name or "Applicant"),
    )
    if decl_text:
        story1.append(Paragraph(escape(decl_text), st["body"]))
    story1.append(
        Paragraph(
            f"Declaration Accepted: {'Yes' if app.declaration_accepted else 'No'} | "
            f"Place: {_safe(app.declaration_place)} | Date: {_safe(app.declaration_date)} | "
            f"Applicant / PI: {_safe(app.pi_signature_name)}",
            st["body"],
        )
    )
    if spec.get("has_copi_signature") and app.copi_signature_name:
        story1.append(
            Paragraph(
                f"Co-PI Place: {_safe(app.copi_place)} | Date: {_safe(app.copi_date)} | Co-PI: {_safe(app.copi_signature_name)}",
                st["body"],
            )
        )
    story1.append(
        Paragraph(
            f"<b>{escape(spec['countersign_heading'])}</b><br/>"
            f"Name: {_safe(app.countersign_name)}<br/>"
            f"Designation: {_safe(app.countersign_designation)}<br/>"
            f"Address: {_safe(app.countersign_address)}",
            st["body"],
        )
    )
    if spec.get("countersign_extra_fields"):
        story1.append(
            Paragraph(
                f"ISPPD No.: {_safe(app.countersign_isppd_no)} | "
                f"Mobile: {_safe(app.countersign_mobile)} | Email: {_safe(app.countersign_email)}",
                st["body"],
            )
        )

    doc1.build(story1)

    # 2. Folder 2 Blinded Part III PDF (Zero applicant identity)
    doc2 = SimpleDocTemplate(str(folder2_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    story2: List[Any] = [
        Paragraph(f"{escape(spec['title'])} — Blinded Review Copy", st["title"]),
        Paragraph(f"Reference Code: <b>{escape(app.application_number)}</b> (Folder 2 — Part III Only)", st["subtitle"]),
    ]
    _append_part3_section(story2, st, spec, part3, timeline)
    doc2.build(story2)

    # 3. Package 2 separate folders into ZIP
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(folder1_pdf, arcname=f"Folder_1_Full_Application/{folder1_pdf.name}")
        for att in app.attachments:
            att_path = Path(att.stored_path)
            if att_path.exists():
                zf.write(att_path, arcname=f"Folder_1_Full_Application/Enclosures/{att.attachment_key}_{att.original_filename}")
        zf.write(folder2_pdf, arcname=f"Folder_2_Blinded_Part_III/{folder2_pdf.name}")

    return {"folder1_pdf": folder1_pdf, "folder2_pdf": folder2_pdf, "zip": zip_path}

import re
from typing import Any, Dict, List

from .grant_catalog import GRANT_CATALOG, PART1_FIELDS


def count_words(value: Any) -> int:
    """Count whitespace-delimited words in text."""
    if value is None:
        return 0
    text = str(value).strip()
    if not text:
        return 0
    return len(re.findall(r"\S+", text))


def validate_submission_payload(
    grant_type: str,
    part1: Dict[str, Any],
    part2: Dict[str, Any],
    part3: Dict[str, Any],
    timeline: List[Dict[str, Any]],
    declaration_accepted: bool,
    declaration_place: str | None,
    declaration_date: Any,
    pi_signature_name: str | None,
    countersign_name: str | None,
    countersign_designation: str | None,
    countersign_address: str | None,
    countersign_isppd_no: str | None,
    countersign_mobile: str | None,
    countersign_email: str | None,
    uploaded_attachment_keys: set[str],
) -> List[str]:
    """
    Validate all required fields, word limits, character limits, and mandatory attachments
    before allowing final submission.
    """
    errors: List[str] = []
    spec = GRANT_CATALOG.get(grant_type)
    if not spec:
        return [f"Unknown grant type: {grant_type}"]

    # Part I
    for field in PART1_FIELDS:
        if field.get("required") and not str(part1.get(field["name"], "")).strip():
            errors.append(f"Part I - '{field['label']}' is required.")

    # Part II
    for field in spec["part2_fields"]:
        val = part2.get(field["name"])
        cond = field.get("conditional_on")
        is_required = bool(field.get("required"))
        if cond and part2.get(cond["field"]) == cond["equals"]:
            is_required = True

        if is_required and (val is None or str(val).strip() == ""):
            errors.append(f"Part II - '{field['label']}' is required.")

        if val is not None and "max_chars" in field and len(str(val)) > field["max_chars"]:
            errors.append(
                f"Part II - '{field['label']}' exceeds {field['max_chars']} character limit "
                f"({len(str(val))} characters)."
            )

        if val is not None and val != "" and field.get("type") == "number":
            try:
                num = float(val)
                if "min" in field and num < field["min"]:
                    errors.append(f"Part II - '{field['label']}' must be >= {field['min']}.")
            except (TypeError, ValueError):
                errors.append(f"Part II - '{field['label']}' must be a valid number.")

    # Part III
    for field in spec["part3_fields"]:
        val = part3.get(field["name"])
        if field.get("required") and (val is None or str(val).strip() == ""):
            errors.append(f"Part III - '{field['label']}' is required.")

        if val is not None and "max_words" in field:
            words = count_words(val)
            if words > field["max_words"]:
                errors.append(
                    f"Part III - '{field['label']}' exceeds max {field['max_words']} words ({words} words)."
                )

        if val is not None and val != "" and field.get("type") == "number":
            try:
                num = int(val)
                if "min" in field and num < field["min"]:
                    errors.append(f"Part III - '{field['label']}' must be >= {field['min']}.")
                if "max" in field and num > field["max"]:
                    errors.append(f"Part III - '{field['label']}' must be <= {field['max']}.")
            except (TypeError, ValueError):
                errors.append(f"Part III - '{field['label']}' must be a whole number.")

    # Gantt/timeline check for Research grants
    if spec.get("has_timeline_gantt"):
        has_notes = bool(str(part3.get("timeline_gantt_notes", "")).strip())
        has_rows = len(timeline) > 0
        has_file = "gantt_chart_file" in uploaded_attachment_keys
        if not (has_notes or has_rows or has_file):
            errors.append(
                "Part III - Provide project timeline / Gantt chart (description, timeline rows, or uploaded file)."
            )

    # Attachments
    is_rct = bool(part3.get("is_rct"))
    for att in spec["attachments"]:
        must_upload = bool(att.get("required")) or (bool(att.get("required_if_rct")) and is_rct)
        if must_upload and att["key"] not in uploaded_attachment_keys:
            errors.append(f"Mandatory attachment missing: {att['label']}")

    # Declaration & Countersign
    if not declaration_accepted:
        errors.append("Declaration must be accepted before submitting.")
    if not (declaration_place or "").strip():
        errors.append("Declaration Place is required.")
    if not declaration_date:
        errors.append("Declaration Date is required.")
    if not (pi_signature_name or "").strip():
        errors.append("Applicant / Researcher Name & Signature confirmation is required.")

    if not (countersign_name or "").strip():
        errors.append("Countersigning Authority Name is required.")
    if not (countersign_designation or "").strip():
        errors.append("Countersigning Authority Designation is required.")
    if not (countersign_address or "").strip():
        errors.append("Countersigning Authority Complete Address is required.")

    if spec.get("countersign_extra_fields"):
        if not (countersign_isppd_no or "").strip():
            errors.append("Countersigning Authority ISPPD Number is required for Travel Grant.")
        if not (countersign_mobile or "").strip():
            errors.append("Countersigning Authority Mobile Number is required for Travel Grant.")
        if not (countersign_email or "").strip():
            errors.append("Countersigning Authority Email ID is required for Travel Grant.")

    return errors

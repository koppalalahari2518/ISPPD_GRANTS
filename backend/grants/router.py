import json
import uuid
from typing import Any, Dict, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .dependencies import get_current_member, get_db
from .grant_catalog import CYCLE_YEAR, PART1_FIELDS, get_eligible_grants_for_member
from .models import GrantApplication, utcnow_naive
from .schemas import ApplicationOut, ApplicationSaveIn, MemberOut
from .validation import validate_submission_payload

router = APIRouter(tags=["ISPPD Grants"])


def _serialize_application(app: GrantApplication) -> ApplicationOut:
    return ApplicationOut(
        id=app.id,
        application_number=app.application_number,
        member_id=app.member_id,
        isppd_reg_no=app.isppd_reg_no,
        membership_type=app.membership_type,
        grant_type=app.grant_type,
        cycle_year=app.cycle_year,
        status=app.status,
        part1=json.loads(app.part1_json or "{}"),
        part2=json.loads(app.part2_json or "{}"),
        part3=json.loads(app.part3_json or "{}"),
        timeline=json.loads(app.timeline_json or "[]"),
        declaration_accepted=app.declaration_accepted,
        declaration_place=app.declaration_place,
        declaration_date=app.declaration_date,
        pi_signature_name=app.pi_signature_name,
        copi_place=app.copi_place,
        copi_date=app.copi_date,
        copi_signature_name=app.copi_signature_name,
        countersign_name=app.countersign_name,
        countersign_designation=app.countersign_designation,
        countersign_address=app.countersign_address,
        countersign_isppd_no=app.countersign_isppd_no,
        countersign_mobile=app.countersign_mobile,
        countersign_email=app.countersign_email,
        submitted_at=app.submitted_at,
        created_at=app.created_at,
        updated_at=app.updated_at,
    )


def _prefill_part1(member: MemberOut) -> Dict[str, Any]:
    age_gender = " / ".join(
        [str(x) for x in [f"{member.age} yrs" if member.age else "", member.gender or ""] if x]
    )
    return {
        "name": member.name,
        "age_gender": age_gender,
        "affiliation": member.affiliation or "",
        "designation": member.designation or "",
        "city_state": member.city_state or "",
        "pin_code": member.pin_code or "",
        "telephone": member.telephone or "",
        "mobile_phone": member.mobile_phone or "",
        "email": member.email,
        "isppd_reg_no": member.isppd_reg_no,
        "dci_reg_no_validity": member.dci_reg_no_validity or "",
        "home_address": member.home_address or "",
    }


def _generate_app_number(grant_type: str) -> str:
    prefix_map = {
        "TRAVEL_LIFE": "TG",
        "RESEARCH_LIFE": "RGL",
        "RESEARCH_STUDENT": "RGS",
    }
    short = prefix_map.get(grant_type, "GR")
    token = uuid.uuid4().hex[:6].upper()
    return f"ISPPD-2026-{short}-{token}"


def _get_owned_application(app_id: int, member: MemberOut, db: Session) -> GrantApplication:
    app = (
        db.query(GrantApplication)
        .filter(GrantApplication.id == app_id, GrantApplication.member_id == member.id)
        .first()
    )
    if not app:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grant application not found.")
    return app


@router.get("/me")
def get_member_portal_context(member: MemberOut = Depends(get_current_member)):
    """Return logged-in member profile, prefilled Part I, and auto-filtered grant dropdown options."""
    return {
        "member": member,
        "prefilled_part1": _prefill_part1(member),
        "part1_fields": PART1_FIELDS,
        "available_grants": get_eligible_grants_for_member(member),
    }


@router.get("/applications", response_model=List[ApplicationOut])
def list_my_applications(
    member: MemberOut = Depends(get_current_member),
    db: Session = Depends(get_db),
):
    apps = (
        db.query(GrantApplication)
        .filter(GrantApplication.member_id == member.id)
        .order_by(GrantApplication.updated_at.desc())
        .all()
    )
    return [_serialize_application(a) for a in apps]


@router.post("/applications/draft", response_model=ApplicationOut)
def save_draft_application(
    payload: ApplicationSaveIn,
    member: MemberOut = Depends(get_current_member),
    db: Session = Depends(get_db),
):
    """Create or update a draft grant application for an eligible grant type."""
    options = {g["grant_type"]: g for g in get_eligible_grants_for_member(member)}
    if payload.grant_type not in options:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Grant type '{payload.grant_type}' is not available for {member.membership_type} members.",
        )

    if payload.application_id:
        app = _get_owned_application(payload.application_id, member, db)
        if app.status == "SUBMITTED":
            raise HTTPException(status_code=400, detail="Submitted applications cannot be edited.")
    else:
        app = GrantApplication(
            application_number=_generate_app_number(payload.grant_type),
            member_id=member.id,
            isppd_reg_no=member.isppd_reg_no,
            membership_type=member.membership_type,
            grant_type=payload.grant_type,
            cycle_year=CYCLE_YEAR,
            status="DRAFT",
        )
        db.add(app)

    app.grant_type = payload.grant_type
    app.part1_json = json.dumps(payload.part1 or _prefill_part1(member))
    app.part2_json = json.dumps(payload.part2)
    app.part3_json = json.dumps(payload.part3)
    app.timeline_json = json.dumps([row.model_dump() for row in payload.timeline])

    app.declaration_accepted = payload.declaration_accepted
    app.declaration_place = payload.declaration_place
    app.declaration_date = payload.declaration_date
    app.pi_signature_name = payload.pi_signature_name
    app.copi_place = payload.copi_place
    app.copi_date = payload.copi_date
    app.copi_signature_name = payload.copi_signature_name

    app.countersign_name = payload.countersign_name
    app.countersign_designation = payload.countersign_designation
    app.countersign_address = payload.countersign_address
    app.countersign_isppd_no = payload.countersign_isppd_no
    app.countersign_mobile = payload.countersign_mobile
    app.countersign_email = payload.countersign_email

    db.commit()
    db.refresh(app)
    return _serialize_application(app)


@router.post("/applications/{app_id}/submit", response_model=ApplicationOut)
def submit_application(
    app_id: int,
    member: MemberOut = Depends(get_current_member),
    db: Session = Depends(get_db),
):
    """Validate eligibility, word/character limits, and submit application into MSSQL."""
    app = _get_owned_application(app_id, member, db)
    if app.status == "SUBMITTED":
        return _serialize_application(app)

    options = {g["grant_type"]: g for g in get_eligible_grants_for_member(member)}
    grant_info = options.get(app.grant_type)
    if not grant_info or not grant_info["is_eligible"]:
        reasons = grant_info["ineligibility_reasons"] if grant_info else ["Grant not permitted for membership type."]
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail={"message": "Eligibility requirements not met.", "errors": reasons},
        )

    part1 = json.loads(app.part1_json or "{}")
    part2 = json.loads(app.part2_json or "{}")
    part3 = json.loads(app.part3_json or "{}")
    timeline = json.loads(app.timeline_json or "[]")

    errors = validate_submission_payload(
        grant_type=app.grant_type,
        part1=part1,
        part2=part2,
        part3=part3,
        timeline=timeline,
        declaration_accepted=app.declaration_accepted,
        declaration_place=app.declaration_place,
        declaration_date=app.declaration_date,
        pi_signature_name=app.pi_signature_name,
        countersign_name=app.countersign_name,
        countersign_designation=app.countersign_designation,
        countersign_address=app.countersign_address,
        countersign_isppd_no=app.countersign_isppd_no,
        countersign_mobile=app.countersign_mobile,
        countersign_email=app.countersign_email,
    )
    if errors:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail={"message": "Please complete all required fields before submitting.", "errors": errors},
        )

    app.status = "SUBMITTED"
    app.submitted_at = utcnow_naive()

    db.commit()
    db.refresh(app)
    return _serialize_application(app)

from datetime import date, datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, Field


class MemberOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    isppd_reg_no: str
    name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    membership_type: str  # "LIFE" | "STUDENT"
    membership_start_date: Optional[date] = None
    pg_year: Optional[int] = None
    national_events_attended: int = 0
    last_grant_received_date: Optional[date] = None
    last_grant_details: Optional[str] = None
    affiliation: Optional[str] = None
    designation: Optional[str] = None
    city_state: Optional[str] = None
    pin_code: Optional[str] = None
    telephone: Optional[str] = None
    mobile_phone: Optional[str] = None
    email: str
    dci_reg_no_validity: Optional[str] = None
    home_address: Optional[str] = None


class TimelineRow(BaseModel):
    task: str
    start_month: int = Field(ge=1, le=12)
    end_month: int = Field(ge=1, le=12)


class AttachmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    attachment_key: str
    attachment_label: str
    original_filename: str
    content_type: str
    file_size: int
    uploaded_at: datetime


class ApplicationSaveIn(BaseModel):
    application_id: Optional[int] = None
    grant_type: str
    part1: Dict[str, Any] = Field(default_factory=dict)
    part2: Dict[str, Any] = Field(default_factory=dict)
    part3: Dict[str, Any] = Field(default_factory=dict)
    timeline: List[TimelineRow] = Field(default_factory=list)

    declaration_accepted: bool = False
    declaration_place: Optional[str] = None
    declaration_date: Optional[date] = None
    pi_signature_name: Optional[str] = None
    copi_place: Optional[str] = None
    copi_date: Optional[date] = None
    copi_signature_name: Optional[str] = None

    countersign_name: Optional[str] = None
    countersign_designation: Optional[str] = None
    countersign_address: Optional[str] = None
    countersign_isppd_no: Optional[str] = None
    countersign_mobile: Optional[str] = None
    countersign_email: Optional[str] = None


class ApplicationOut(BaseModel):
    id: int
    application_number: str
    member_id: int
    isppd_reg_no: str
    membership_type: str
    grant_type: str
    cycle_year: str
    status: str
    part1: Dict[str, Any]
    part2: Dict[str, Any]
    part3: Dict[str, Any]
    timeline: List[Dict[str, Any]]
    declaration_accepted: bool
    declaration_place: Optional[str] = None
    declaration_date: Optional[date] = None
    pi_signature_name: Optional[str] = None
    copi_place: Optional[str] = None
    copi_date: Optional[date] = None
    copi_signature_name: Optional[str] = None
    countersign_name: Optional[str] = None
    countersign_designation: Optional[str] = None
    countersign_address: Optional[str] = None
    countersign_isppd_no: Optional[str] = None
    countersign_mobile: Optional[str] = None
    countersign_email: Optional[str] = None
    submitted_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    attachments: List[AttachmentOut] = Field(default_factory=list)

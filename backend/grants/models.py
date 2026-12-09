from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, Date, DateTime, Integer, String, Text
from sqlalchemy.orm import declarative_base

# Dev team: replace with `from app.database import Base` to share your existing SQLAlchemy Base
Base = declarative_base()


def utcnow_naive() -> datetime:
    """Return naive UTC datetime compatible with MSSQL DATETIME2."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


class GrantApplication(Base):
    """Stores drafts and submitted applications for all 3 ISPPD grant forms."""

    __tablename__ = "grant_applications"

    id = Column(Integer, primary_key=True, index=True)
    application_number = Column(String(64), unique=True, index=True, nullable=False)
    member_id = Column(Integer, index=True, nullable=False)
    isppd_reg_no = Column(String(64), index=True, nullable=False)
    membership_type = Column(String(20), nullable=False)  # 'LIFE' | 'STUDENT'
    grant_type = Column(String(32), index=True, nullable=False)  # TRAVEL_LIFE | RESEARCH_LIFE | RESEARCH_STUDENT
    cycle_year = Column(String(16), default="2026-27", nullable=False)
    status = Column(String(24), default="DRAFT", index=True, nullable=False)

    part1_json = Column(Text, default="{}", nullable=False)
    part2_json = Column(Text, default="{}", nullable=False)
    part3_json = Column(Text, default="{}", nullable=False)
    timeline_json = Column(Text, default="[]", nullable=False)

    declaration_accepted = Column(Boolean, default=False, nullable=False)
    declaration_place = Column(String(120), nullable=True)
    declaration_date = Column(Date, nullable=True)
    pi_signature_name = Column(String(200), nullable=True)
    copi_place = Column(String(120), nullable=True)
    copi_date = Column(Date, nullable=True)
    copi_signature_name = Column(String(200), nullable=True)

    countersign_name = Column(String(200), nullable=True)
    countersign_designation = Column(String(200), nullable=True)
    countersign_address = Column(Text, nullable=True)
    countersign_isppd_no = Column(String(64), nullable=True)
    countersign_mobile = Column(String(40), nullable=True)
    countersign_email = Column(String(200), nullable=True)

    submitted_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=utcnow_naive, nullable=False)
    updated_at = Column(DateTime, default=utcnow_naive, onupdate=utcnow_naive, nullable=False)

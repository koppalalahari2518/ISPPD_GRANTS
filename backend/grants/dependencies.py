from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from .schemas import MemberOut


def get_db():
    """
    DEV TEAM INTEGRATION HOOK:
    Replace this with your main website's SQLAlchemy MSSQL `get_db` dependency, e.g.:
        from app.db.session import get_db
    """
    raise NotImplementedError("Wire grants.dependencies.get_db to your live MSSQL get_db dependency.")


def get_current_member(db: Session = Depends(get_db)) -> MemberOut:
    """
    DEV TEAM INTEGRATION HOOK:
    Resolve and return the currently logged-in ISPPD member as `MemberOut`
    from your main website's JWT/session + MSSQL Members table.

    Required fields on MemberOut:
      id, isppd_reg_no, name, membership_type ('LIFE' | 'STUDENT'), email
    Optional eligibility & prefill fields:
      age, gender, membership_start_date, pg_year (1/2/3), national_events_attended,
      last_grant_received_date, affiliation, designation, city_state, pin_code,
      telephone, mobile_phone, dci_reg_no_validity, home_address
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Wire grants.dependencies.get_current_member to your live portal authentication.",
    )

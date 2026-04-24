from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.reports import WeeklyReportResponse
from app.services.reports import build_weekly_report

router = APIRouter()


@router.get("/report", response_model=WeeklyReportResponse)
def get_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> WeeklyReportResponse:
    return build_weekly_report(db=db, user_id=current_user.id)

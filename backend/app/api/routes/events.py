from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.friction_event import FrictionEvent
from app.models.user import User
from app.schemas.events import FrictionEventCreate, FrictionEventRead

router = APIRouter()


@router.post("", response_model=FrictionEventRead, status_code=status.HTTP_201_CREATED)
def create_event(
    payload: FrictionEventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> FrictionEvent:
    event = FrictionEvent(
        user_id=current_user.id,
        event_type=payload.event_type,
        app_name=payload.app_name,
        friction_level=payload.friction_level,
        user_response=payload.user_response,
        timestamp=payload.timestamp or datetime.now(timezone.utc),
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.get("", response_model=list[FrictionEventRead])
def list_events(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[FrictionEvent]:
    return (
        db.query(FrictionEvent)
        .filter(FrictionEvent.user_id == current_user.id)
        .order_by(FrictionEvent.timestamp.desc())
        .limit(limit)
        .all()
    )

from datetime import datetime, timezone

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.purchase_intercept import PurchaseIntercept
from app.models.user import User
from app.schemas.purchase import (
    PurchaseAnalysisRequest,
    PurchaseAnalysisResponse,
    PurchaseInterceptCreate,
)
from app.services.ai_analysis import analyze_purchase

router = APIRouter()


@router.post("/analyze", response_model=PurchaseAnalysisResponse)
def analyze_purchase_intent(
    payload: PurchaseAnalysisRequest,
    current_user: User = Depends(get_current_user),
) -> PurchaseAnalysisResponse:
    _ = current_user
    return analyze_purchase(payload)


@router.post("/intercepts", status_code=201)
def create_purchase_intercept(
    payload: PurchaseInterceptCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict[str, str]:
    row = PurchaseIntercept(
        user_id=current_user.id,
        item_name=payload.item_name,
        store=payload.store,
        estimated_price=payload.estimated_price,
        ai_analysis=payload.ai_analysis,
        user_decision=payload.user_decision,
        timestamp=datetime.now(timezone.utc),
    )
    db.add(row)
    db.commit()
    return {"status": "saved"}

from typing import Literal

from pydantic import BaseModel, Field


class PurchaseAnalysisRequest(BaseModel):
    item_name: str = Field(min_length=1, max_length=255)
    category: str = Field(min_length=1, max_length=120)
    store: str = Field(min_length=1, max_length=120)
    estimated_price: float = Field(gt=0)
    currency: str = Field(default="BDT", min_length=3, max_length=8)


class PurchaseAnalysisResponse(BaseModel):
    risk_level: Literal["low", "medium", "high"]
    message: str
    suggested_action: Literal["buy_if_planned", "defer_72h", "skip_now"]


class PurchaseInterceptCreate(BaseModel):
    item_name: str
    store: str
    estimated_price: float
    ai_analysis: str
    user_decision: Literal["abandoned", "deferred", "purchased_anyway"]

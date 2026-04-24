from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class FrictionEventCreate(BaseModel):
    event_type: Literal["scroll_limit", "purchase_intercept", "time_wall"]
    app_name: str = Field(min_length=1, max_length=120)
    friction_level: int = Field(ge=1, le=4)
    user_response: Literal["dismissed", "overridden", "complied"]
    timestamp: datetime | None = None


class FrictionEventRead(BaseModel):
    id: int
    event_type: str
    app_name: str
    friction_level: int
    user_response: str
    timestamp: datetime

    model_config = {"from_attributes": True}

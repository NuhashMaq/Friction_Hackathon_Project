from datetime import datetime

from pydantic import BaseModel


class TopAppStat(BaseModel):
    app_name: str
    events: int


class WeeklyReportResponse(BaseModel):
    week_start: datetime
    week_end: datetime
    friction_events_count: int
    purchase_intercepts: int
    purchases_deferred: int
    estimated_time_saved_minutes: int
    top_apps: list[TopAppStat]
    ai_insight: str

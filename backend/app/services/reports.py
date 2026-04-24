from collections import Counter
from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.models.friction_event import FrictionEvent
from app.models.purchase_intercept import PurchaseIntercept
from app.schemas.reports import TopAppStat, WeeklyReportResponse


def build_weekly_report(db: Session, user_id: int) -> WeeklyReportResponse:
    now = datetime.now(timezone.utc)
    week_start = now - timedelta(days=7)

    events = (
        db.query(FrictionEvent)
        .filter(FrictionEvent.user_id == user_id, FrictionEvent.timestamp >= week_start)
        .all()
    )
    purchases = (
        db.query(PurchaseIntercept)
        .filter(PurchaseIntercept.user_id == user_id, PurchaseIntercept.timestamp >= week_start)
        .all()
    )

    app_counts = Counter(event.app_name for event in events)
    top_apps = [TopAppStat(app_name=name, events=count) for name, count in app_counts.most_common(5)]

    medium_or_higher_events = sum(1 for event in events if event.friction_level >= 2)
    estimated_time_saved = medium_or_higher_events * 2
    deferred_count = sum(1 for item in purchases if item.user_decision == "deferred")

    if top_apps:
        insight = (
            f"Most interventions happened on {top_apps[0].app_name}. "
            "Consider stricter evening cooldown limits for that app."
        )
    else:
        insight = "Not enough weekly activity yet. Keep using the app to unlock trend insights."

    return WeeklyReportResponse(
        week_start=week_start,
        week_end=now,
        friction_events_count=len(events),
        purchase_intercepts=len(purchases),
        purchases_deferred=deferred_count,
        estimated_time_saved_minutes=estimated_time_saved,
        top_apps=top_apps,
        ai_insight=insight,
    )

from fastapi import APIRouter

from app.api.routes import auth, events, purchase, reports

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(events.router, prefix="/events", tags=["events"])
api_router.include_router(reports.router, tags=["reports"])
api_router.include_router(purchase.router, prefix="/purchase", tags=["purchase"])

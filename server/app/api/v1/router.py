from fastapi import APIRouter

from app.api.v1.endpoints import auth
from app.api.v1.endpoints import step_activity
api_router = APIRouter()

api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"],
)

api_router.include_router(
    step_activity.router,
    prefix="/step_activity",
    tags=["Step Activity Tracking"],
)
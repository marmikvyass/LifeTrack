from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.schema.step_activity import StepSyncRequest, StepSyncResponse, TodayStepResponse, StepHistoryResponse
from app.services.step_service import StepService


router = APIRouter()

@router.post('/steps/sync', response_model=StepSyncResponse, status_code=status.HTTP_201_CREATED)
async def step_sync(request : StepSyncRequest, db : Session = Depends(get_db), current_user = Depends(get_current_user)):
    try:
        result = StepService.sync_daily_snapshot(
            db = db,
            user_id=current_user.id,
            event_id=request.event_id,
            activity_date=request.activity_date,
            total_steps=request.total_steps,
            snapshot_at=request.snapshot_at,
            timezone_name=request.timezone_name,
        )
        return result
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        )

@router.get('/today', response_model=TodayStepResponse)
@router.get(
    "/today",
    response_model=TodayStepResponse,
)
def get_today_steps(
    timezone_name: str = Query(
        default="Asia/Kolkata",
        description="User's IANA timezone",
    ),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return StepService.get_today_steps(
            db=db,
            user_id=current_user.id,
            timezone_name=timezone_name,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        )

@router.get(
    "/history",
    response_model=StepHistoryResponse,
)
def get_step_history(
    days: int = Query(default=7, ge=7, le=30),
    timezone_name: str = Query(default="Asia/Kolkata"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return StepService.get_step_history(
            db=db,
            user_id=current_user.id,
            days=days,
            timezone_name=timezone_name,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        )
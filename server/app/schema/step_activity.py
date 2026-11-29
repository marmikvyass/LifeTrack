
from datetime import date, datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class StepSyncRequest(BaseModel):

    event_id: UUID

    activity_date: date

    total_steps: int = Field(
        ge=0,
        le=100_000,
        description="Total steps recorded for this day",
    )

    snapshot_at: datetime

    timezone_name: str = Field(
        min_length=1,
        max_length=100,
        examples=["Asia/Kolkata"],
    )

    @field_validator("snapshot_at")
    @classmethod
    def validate_snapshot_timezone(cls, value: datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError(
                "snapshot_at must include timezone information"
            )

        return value


class StepSyncResponse(BaseModel):

    success: bool

    status: Literal[
        "updated",
        "duplicate",
        "stale",
    ]

    message: str

    activity_date: date | None = None

    total_steps: int | None = None

class TodayStepResponse(BaseModel):
    activity_date: date
    total_steps: int
    last_synced_at: datetime | None = None
    goal_steps: int = 10000
    remaining_steps: int
    progress_percentage: float


class StepHistoryItem(BaseModel):
    activity_date: date
    total_steps: int


class StepHistoryResponse(BaseModel):
    start_date: date
    end_date: date
    total_steps: int
    average_steps: float
    days: list[StepHistoryItem]

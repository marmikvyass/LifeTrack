
import uuid

from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from sqlalchemy.orm import Session

from app.repositories.step_repository import StepRepository

class StepService:

    MAX_DAILY_STEPS = 100_000

    @staticmethod
    def sync_daily_snapshot(
        db: Session,
        user_id: uuid.UUID,
        event_id: uuid.UUID,
        activity_date: date,
        total_steps: int,
        snapshot_at: datetime,
        timezone_name: str,
    ) -> dict:

        # 1. Validate step count.
        if isinstance(total_steps, bool) or not isinstance(total_steps, int):
            raise ValueError("total_steps must be an integer.")

        if total_steps < 0:
            raise ValueError("total_steps cannot be negative.")

        if total_steps > StepService.MAX_DAILY_STEPS:
            raise ValueError("Daily step count exceeds the allowed limit.")

        # 2. Validate event ID.
        if not isinstance(event_id, uuid.UUID):
            raise ValueError("Invalid event ID.")

        # 3. Validate activity date.
        if not isinstance(activity_date, date) or isinstance(activity_date, datetime):
            raise ValueError("Invalid activity date.")

        # 4. Validate snapshot timestamp.
        if (
            snapshot_at.tzinfo is None
            or snapshot_at.utcoffset() is None
        ):
            raise ValueError(
                "snapshot_at must include timezone information."
            )

        snapshot_at = snapshot_at.astimezone(timezone.utc)

        current_time = datetime.now(timezone.utc)

        if snapshot_at > current_time:
            raise ValueError("Snapshot timestamp cannot be in the future.")

        # 5. Validate timezone.
        try:
            user_timezone = ZoneInfo(timezone_name)
        except (ZoneInfoNotFoundError, TypeError):
            raise ValueError("Invalid timezone.")

        # 6. Prevent future activity dates.
        today = current_time.astimezone(user_timezone).date()

        if activity_date > today:
            raise ValueError("Activity date cannot be in the future.")

        # 7. Save snapshot through repository.
        result = StepRepository.record_snapshot(
            db=db,
            user_id=user_id,
            event_id=event_id,
            activity_date=activity_date,
            total_steps=total_steps,
            snapshot_at=snapshot_at,
        )

        # 8. Handle duplicate event.
        if result["duplicate"]:
            return {
                "success": True,
                "status": "duplicate",
                "message": "This sync event was already processed.",
            }

        # 9. Handle stale snapshot.
        if not result["updated"]:
            return {
                "success": True,
                "status": "stale",
                "message": "An equal or newer snapshot already exists.",
            }

        return {
            "success": True,
            "status": "updated",
            "activity_date": activity_date.isoformat(),
            "total_steps": total_steps,
            "message": "Daily steps synchronized successfully.",
        }

    @staticmethod
    def get_today_steps(
            db: Session,
            user_id: uuid.UUID,
            timezone_name: str,
    ) -> dict:

        # Validate timezone
        try:
            user_timezone = ZoneInfo(timezone_name)
        except (ZoneInfoNotFoundError, TypeError):
            raise ValueError("Invalid timezone.")

        # Get today's date in user's timezone
        today = datetime.now(user_timezone).date()

        # Fetch daily activity
        activity = StepRepository.get_daily_step_activity(
            db=db,
            user_id=user_id,
            activity_date=today,
        )

        # Handle days with no recorded activity
        total_steps = activity.total_steps if activity else 0
        goal_steps = 10000

        return {
            "activity_date": today,
            "total_steps": total_steps,
            "last_synced_at": (
                activity.last_synced_at if activity else None
            ),
            "goal_steps": goal_steps,
            "remaining_steps": max(goal_steps - total_steps, 0),
            "progress_percentage": round(
                min(total_steps / goal_steps * 100, 100), 2
            ),
        }

    @staticmethod
    def get_step_history(
            db: Session,
            user_id: uuid.UUID,
            days: int,
            timezone_name: str,
    ) -> dict:

        if days not in (7, 30):
            raise ValueError("Days must be either 7 or 30.")

        try:
            user_timezone = ZoneInfo(timezone_name)
        except (ZoneInfoNotFoundError, TypeError):
            raise ValueError("Invalid timezone.")

        today = datetime.now(user_timezone).date()

        from datetime import timedelta

        start_date = today - timedelta(days=days - 1)

        records = StepRepository.get_step_history(
            db=db,
            user_id=user_id,
            start_date=start_date,
            end_date=today,
        )

        # Convert database records into a date lookup.
        records_by_date = {
            record.activity_date: record.total_steps
            for record in records
        }

        # Include dates with zero steps.
        history = []

        for day_offset in range(days):
            current_date = start_date + timedelta(days=day_offset)

            history.append({
                "activity_date": current_date,
                "total_steps": records_by_date.get(current_date, 0),
            })

        total_steps = sum(item["total_steps"] for item in history)

        return {
            "start_date": start_date,
            "end_date": today,
            "total_steps": total_steps,
            "average_steps": round(total_steps / days, 2),
            "days": history,
        }

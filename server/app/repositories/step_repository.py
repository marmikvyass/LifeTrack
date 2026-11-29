
import uuid

from datetime import date, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert

from app.models.daily_steps import DailyStepActivity
from app.models.daily_step_sync import StepSyncEvent


class StepRepository:

    @staticmethod
    def record_snapshot(
        db: Session,
        user_id: uuid.UUID,
        event_id: uuid.UUID,
        activity_date: date,
        total_steps: int,
        snapshot_at: datetime,
    ) -> dict:
        """
        Records a daily step snapshot.

        Duplicate events are ignored.
        Older snapshots cannot overwrite newer snapshots.
        """

        try:
            # 1. Record the incoming sync event.
            event_statement = (
                insert(StepSyncEvent)
                .values(
                    user_id=user_id,
                    event_id=event_id,
                    activity_date=activity_date,
                    total_steps=total_steps,
                    snapshot_at=snapshot_at,
                )
                .on_conflict_do_nothing(
                    index_elements=[
                        StepSyncEvent.user_id,
                        StepSyncEvent.event_id,
                    ]
                )
                .returning(StepSyncEvent.id)
            )

            inserted_event = db.execute(
                event_statement
            ).scalar_one_or_none()

            # 2. Ignore duplicate requests.
            if inserted_event is None:
                db.rollback()

                return {
                    "duplicate": True,
                    "updated": False,
                }

            # 3. Insert or update the daily snapshot.
            activity_statement = (
                insert(DailyStepActivity)
                .values(
                    user_id=user_id,
                    activity_date=activity_date,
                    total_steps=total_steps,
                    last_synced_at=snapshot_at,
                )
                .on_conflict_do_update(
                    index_elements=[
                        DailyStepActivity.user_id,
                        DailyStepActivity.activity_date,
                    ],
                    set_={
                        "total_steps": total_steps,
                        "last_synced_at": snapshot_at,
                        "updated_at": func.now(),
                    },
                    where=(
                        DailyStepActivity.last_synced_at
                        < snapshot_at
                    ),
                )
                .returning(DailyStepActivity.id)
            )

            updated_activity = db.execute(
                activity_statement
            ).scalar_one_or_none()

            # 4. Commit event and activity atomically.
            db.commit()

            return {
                "duplicate": False,
                "updated": updated_activity is not None,
            }

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_daily_step_activity(db : Session, user_id: uuid.UUID, activity_date : date):
        fetch_daily_step_activity = select(DailyStepActivity).where(
            DailyStepActivity.user_id == user_id,
            DailyStepActivity.activity_date == activity_date,
        )

        return db.scalar(fetch_daily_step_activity)

    @staticmethod
    def get_step_history(db : Session, user_id: uuid.UUID, start_date: date, end_date: date):
        fetch_step_history = (
            select(DailyStepActivity).where(
                DailyStepActivity.user_id == user_id,
                DailyStepActivity.activity_date >= start_date,
                DailyStepActivity.activity_date <= end_date,
            ).order_by(DailyStepActivity.activity_date.asc())
        )

        return db.scalars(fetch_step_history).all()
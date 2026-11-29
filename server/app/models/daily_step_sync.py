
import uuid

from datetime import date, datetime

from sqlalchemy import (
    Uuid,
    Date,
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StepSyncEvent(Base):
    __tablename__ = "step_sync_event"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "event_id",
            name="step_sync_user_event",
        ),
        CheckConstraint(
            "total_steps >= 0",
            name="ck_step_sync_nonnegative_steps",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("user.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    event_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        nullable=False,
    )

    activity_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    total_steps: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    snapshot_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    received_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

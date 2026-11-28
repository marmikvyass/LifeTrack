import uuid

from sqlalchemy import String, Boolean, DateTime, func
from sqlalchemy import Uuid

from sqlalchemy.orm import mapped_column, Mapped
from app.core.database import Base


class User(Base):
    __tablename__ = "user"

    id : Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    username : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
    )

    email : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )

    password : Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    is_active : Mapped[Boolean] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    created_at : Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
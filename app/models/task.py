from datetime import datetime
from app.db.base import Base
from sqlalchemy import (
    BigInteger,
    String,
    Text,
    Enum,
    DateTime,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        Enum(
            "open",
            "in_progress",
            "hold",
            "not_done",
            "submitted",
            "completed",
            name="task_status"
        ),
        default="open",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )
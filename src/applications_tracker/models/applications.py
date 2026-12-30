import uuid
from datetime import datetime

from sqlalchemy import VARCHAR, DateTime, Enum, Text, text
from sqlalchemy.orm import Mapped, mapped_column

from applications_tracker.db.base import Base
from applications_tracker.enums import ApplicationStatus

APPLICATION_STATUS_TYPE = Enum(
    ApplicationStatus,
    native_enum=False,
    name="valid_status",
    create_constraint=True,
    length=20,
    values_callable=lambda enum: [item.value for item in enum],
)


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, server_default=text("uuidv7()")
    )
    title: Mapped[str] = mapped_column(VARCHAR(50))
    description: Mapped[str | None] = mapped_column(Text)
    company: Mapped[str] = mapped_column(VARCHAR(50))
    status: Mapped[ApplicationStatus] = mapped_column(
        APPLICATION_STATUS_TYPE, server_default="saved"
    )
    application_link: Mapped[str | None] = mapped_column(VARCHAR(255))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=text("NOW()")
    )

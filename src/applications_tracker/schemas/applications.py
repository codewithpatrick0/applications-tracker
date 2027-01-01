import uuid
from datetime import datetime
from typing import Annotated

from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    PlainSerializer,
    field_validator,
)

from applications_tracker.enums import ApplicationStatus

UrlStr = Annotated[
    HttpUrl, AfterValidator(str), Field(max_length=255), PlainSerializer(str)
]


class ApplicationCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str = Field(min_length=1, max_length=50)
    description: str | None = None
    company: str = Field(min_length=1, max_length=50)
    application_link: UrlStr | None = None

    @field_validator("title")
    @classmethod
    def validate_title_is_not_only_number(cls, title: str) -> str:
        if title.strip().isdigit():
            raise ValueError("Title can't contain only numbers")
        return title

    # PENDING: VALUES LIKE "12 34" OR "12.5" STILL PASS


class ApplicationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    description: str | None
    company: str
    status: ApplicationStatus
    application_link: str | None
    created_at: datetime


class ApplicationChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    # For now, only status
    status: ApplicationStatus

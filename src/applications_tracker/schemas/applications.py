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


class ApplicationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    description: str | None
    company: str
    status: ApplicationStatus
    application_link: str | None
    created_at: datetime

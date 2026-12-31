from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from applications_tracker.db.session import get_session
from applications_tracker.models import Application, StatusRecord
from applications_tracker.schemas import ApplicationCreate, ApplicationRead

application_router = APIRouter(prefix="/applications", tags=["applications"])


@application_router.post(
    "", response_model=ApplicationRead, status_code=status.HTTP_201_CREATED
)
def create_application(
    application: ApplicationCreate, session: Annotated[Session, Depends(get_session)]
) -> Application:

    new_application = Application(**application.model_dump())
    session.add(new_application)
    session.flush()

    session.add(
        StatusRecord(
            application_id=new_application.id,
            status=new_application.status,
        )
    )
    session.commit()
    return new_application

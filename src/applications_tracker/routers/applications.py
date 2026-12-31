from collections.abc import Sequence

from fastapi import APIRouter, status
from sqlalchemy import select

from applications_tracker.dependencies import SessionDep
from applications_tracker.models import Application, StatusRecord
from applications_tracker.schemas import ApplicationCreate, ApplicationRead

application_router = APIRouter(prefix="/applications", tags=["applications"])


@application_router.post(
    "", response_model=ApplicationRead, status_code=status.HTTP_201_CREATED
)
def create_application(
    application: ApplicationCreate, session: SessionDep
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


@application_router.get("", response_model=list[ApplicationRead])
def get_applications(session: SessionDep) -> Sequence[Application]:
    stmt = select(Application).order_by(Application.created_at.desc())
    applications = session.scalars(stmt).all()

    return applications

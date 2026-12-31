import uuid
from collections.abc import Sequence

from fastapi import APIRouter, HTTPException, status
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


@application_router.get("/{application_id}", response_model=ApplicationRead)
def get_application_by_id(
    application_id: uuid.UUID, session: SessionDep
) -> Application:
    application = session.get(Application, application_id)

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Application not found"
        )

    return application

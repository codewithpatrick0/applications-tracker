import uuid
from collections.abc import Sequence

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from applications_tracker.dependencies import (
    SessionDep,
    get_application_or_404,
)
from applications_tracker.models import Application, StatusRecord
from applications_tracker.schemas import (
    ApplicationChange,
    ApplicationCreate,
    ApplicationRead,
)
from applications_tracker.status_transitions import (
    FINAL_STATUSES,
    validate_status_transitions,
)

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
    application = get_application_or_404(session, application_id)

    return application


@application_router.patch("/{application_id}", response_model=ApplicationRead)
def edit_application(
    application_id: uuid.UUID, changes: ApplicationChange, session: SessionDep
) -> Application:

    application = get_application_or_404(session, application_id)

    if application.status in FINAL_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="The final status can't change"
        )
    is_valid = validate_status_transitions(application.status, changes.status)

    if is_valid:
        application.status = changes.status

        session.add(
            StatusRecord(
                application_id=application.id,
                status=application.status,
            )
        )
        session.commit()
        return application

    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail=f"Can't change status from {application.status} to {changes.status}",
    )

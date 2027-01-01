import uuid
from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from applications_tracker.db.session import get_session
from applications_tracker.models import Application

SessionDep = Annotated[Session, Depends(get_session)]


def get_application_or_404(session: Session, application_id: uuid.UUID) -> Application:
    application = session.get(Application, application_id)

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Application not found"
        )

    return application

from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from applications_tracker.db.session import get_session

SessionDep = Annotated[Session, Depends(get_session)]

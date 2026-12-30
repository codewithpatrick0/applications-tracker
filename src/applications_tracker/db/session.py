from collections.abc import Iterator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from applications_tracker.config import settings

engine: Engine = create_engine(settings.postgres_url, echo=True)

SessionLocal: sessionmaker[Session] = sessionmaker(bind=engine)


def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session

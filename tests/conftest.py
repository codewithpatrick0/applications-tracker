from collections.abc import Callable, Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session

from applications_tracker.config import settings
from applications_tracker.db.base import Base
from applications_tracker.db.session import get_session
from applications_tracker.main import app
from applications_tracker.models import Application


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    test_engine = create_engine(
        settings.postgres_url.set(database=f"{settings.postgres_db}_test")
    )
    Base.metadata.create_all(test_engine)

    yield test_engine

    Base.metadata.drop_all(test_engine)
    test_engine.dispose()


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    with engine.connect() as connection:
        # Extern transaction
        transaction = connection.begin()
        session = Session(bind=connection, join_transaction_mode="create_savepoint")

        yield session

        session.close()
        transaction.rollback()


@pytest.fixture
def client(session: Session) -> Iterator[TestClient]:
    def override_get_session() -> Iterator[Session]:
        yield session

    app.dependency_overrides[get_session] = override_get_session

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def application_data() -> dict[str, str]:
    return {
        "title": "Backend Junior Test",
        "description": "Python Test",
        "company": "Anthropic",
        "application_link": "https://example.com/jobs/test",
    }


@pytest.fixture
def make_application(application_data, session) -> Callable[..., Application]:
    def _make_application(**overrides):
        application = Application(**{**application_data, **overrides})

        session.add(application)
        session.flush()
        return application

    return _make_application

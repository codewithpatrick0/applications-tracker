from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from sqlalchemy import select

from applications_tracker.models import StatusRecord


def test_create_application(application_data, session, client):
    response = client.post(
        "/applications",
        json=application_data,
    )

    assert response.status_code == 201

    data = response.json()
    status_record = session.scalars(
        select(StatusRecord).where(StatusRecord.application_id == data["id"])
    ).one()
    assert status_record.status == "saved"


def test_list_applications_returns_empty_list(client):
    response = client.get("/applications")

    assert response.status_code == 200
    assert response.json() == []


def test_list_applications_returns_applications(client, make_application):
    now = datetime.now(ZoneInfo("America/Lima"))
    application = make_application()
    old_application = make_application(
        title="Java Backend", company="OpenAI", created_at=now - timedelta(hours=1)
    )
    response = client.get("/applications")

    assert response.status_code == 200
    data = response.json()

    expected_applications_list = [str(application.id), str(old_application.id)]
    assert [d["id"] for d in data] == expected_applications_list


@pytest.mark.parametrize("title", [3, "123", "", "   "])
def test_create_application_rejects_invalid_title(application_data, client, title):
    response = client.post("/applications", json={**application_data, "title": title})

    assert response.status_code == 422

import uuid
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


def test_create_application_rejects_missing_company(application_data, client):
    del application_data["company"]

    response = client.post("/applications", json=application_data)

    assert response.status_code == 422


@pytest.mark.parametrize(
    "invalid_field",
    [{"status": "rejected"}, {"application_link": "not-a-url"}],
    ids=["status", "link"],
)
def test_create_application_rejects_invalid_field(
    application_data, client, invalid_field
):
    response = client.post("/applications", json={**application_data, **invalid_field})

    assert response.status_code == 422


def test_get_application_by_id(client, make_application):
    application = make_application()

    response = client.get(f"/applications/{application.id}")

    assert response.status_code == 200
    assert response.json()["id"] == str(application.id)


def test_get_application_by_id_returns_404(client):
    response = client.get(f"/applications/{uuid.uuid7()}")

    assert response.status_code == 404
    assert response.json() == {"detail": "Application not found"}


@pytest.mark.parametrize("application_id", ["not-a-id", 2, "123456"])
def test_get_application_by_id_returns_422(client, application_id):

    response = client.get(f"/applications/{application_id}")
    assert response.status_code == 422

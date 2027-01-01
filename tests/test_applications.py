from sqlalchemy import select

from applications_tracker.models import StatusRecord


def test_create_application(session, client):
    response = client.post(
        "/applications",
        json={
            "title": "Backend Junior Test",
            "description": "Python Test",
            "company": "Anthropic",
            "application_link": "https://example.com/jobs/test",
        },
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

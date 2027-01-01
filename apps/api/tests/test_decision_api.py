"""Offline HTTP contract tests for decision CRUD, seeding and export."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.db import Base, get_db_session
from app.main import create_app


@pytest.fixture
def api_client(tmp_path):
    # A file-backed SQLite database permits separate request sessions/threads.
    engine = create_engine(
        f"sqlite:///{tmp_path / 'tradeofflab-test.db'}",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False)
    app = create_app()

    def override_db():
        with session_factory() as session:
            yield session

    app.dependency_overrides[get_db_session] = override_db
    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_decision_crud_and_missing_export(api_client):
    base = "/api/v1/decisions"
    payload = {
        "title": "Choose a database",
        "decision_brief": "Evaluate options for a new product.",
        "question": "Which database fits the project?",
        "context": "Small team with a limited budget.",
    }
    created = api_client.post(base, json=payload)
    assert created.status_code == 201, created.text
    decision = created.json()
    path = f"{base}/{decision['id']}"
    assert api_client.get(path).json()["title"] == payload["title"]
    listed = api_client.get(base)
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == [decision["id"]]

    updated = api_client.patch(path, json={"title": "Choose an OLTP database"})
    assert updated.status_code == 200
    assert updated.json()["title"] == "Choose an OLTP database"
    assert updated.json()["context"] == payload["context"]

    dossier = api_client.get(f"{path}/export/json")
    assert dossier.status_code == 200
    assert dossier.json()["decision"]["title"] == updated.json()["title"]
    assert dossier.json()["options"] == []
    markdown = api_client.get(f"{path}/export/markdown")
    assert markdown.status_code == 200
    assert markdown.text.startswith("# Choose an OLTP database")

    assert api_client.delete(path).status_code == 204
    assert api_client.get(path).status_code == 404
    assert api_client.get(f"{path}/export/json").status_code == 404
    assert api_client.get(f"{path}/export/markdown").status_code == 404
    assert api_client.delete(path).status_code == 404


def test_seed_is_idempotent_and_exports_core_sections(api_client):
    base = "/api/v1/decisions"
    seeded = api_client.post(f"{base}/seed/bootstrap-example")
    repeated = api_client.post(f"{base}/seed/bootstrap-example")
    assert seeded.status_code == 200, seeded.text
    assert repeated.status_code == 200, repeated.text
    decision = seeded.json()
    assert repeated.json()["id"] == decision["id"]

    path = f"{base}/{decision['id']}"
    response = api_client.get(f"{path}/export/json")
    assert response.status_code == 200, response.text
    dossier = response.json()
    assert len(dossier["options"]) == 3
    assert len(dossier["criteria"]) == 4
    assert dossier["assumptions"]
    assert dossier["evidence"]
    assert dossier["tradeoff_matrix"] is None
    assert dossier["adversarial_review"] is None
    assert dossier["recommendation_memo"] is None
    for section in ("options", "criteria", "assumptions", "evidence"):
        ids = [row["id"] for row in dossier[section]]
        assert len(ids) == len(set(ids))
        assert all(row["decision_id"] == decision["id"] for row in dossier[section])

    markdown = api_client.get(f"{path}/export/markdown")
    assert markdown.status_code == 200
    for heading in ("Options", "Criteria", "Assumptions", "Evidence", "Tradeoff Matrix"):
        assert f"## {heading}" in markdown.text

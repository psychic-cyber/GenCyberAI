
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from backend.app.database.base import Base
from backend.app.database.session import get_db
from backend.app.main import app

# Register all database models.
import backend.app.models  # noqa: F401


@pytest.fixture
def client(tmp_path):
    """Create an isolated database for each API test."""

    database_path = tmp_path / "api_test.db"

    engine = create_engine(
        f"sqlite:///{database_path}",
        connect_args={"check_same_thread": False},
    )

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(
        bind=engine,
        expire_on_commit=False,
    )

    def override_get_db():
        with TestingSessionLocal() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db

    # Do not enter TestClient context here:
    # application lifespan would initialize the real database.
    test_client = TestClient(app)

    try:
        yield test_client
    finally:
        test_client.close()
        app.dependency_overrides.clear()
        engine.dispose()


def test_health_check(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_lab(client):
    response = client.post(
        "/api/labs",
        json={
            "name": "SQL Injection Lab",
            "prompt": "Create an isolated SQL injection training lab",
            "difficulty": "beginner",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "SQL Injection Lab"
    assert data["status"] == "CREATED"
    assert data["container_count"] == 0
    assert data["id"]


def test_list_labs(client):
    client.post(
        "/api/labs",
        json={
            "name": "Training Lab One",
            "prompt": "Create a controlled training environment",
            "difficulty": "beginner",
        },
    )

    response = client.get("/api/labs")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_lab_by_id(client):
    created = client.post(
        "/api/labs",
        json={
            "name": "Training Lab",
            "prompt": "Create an isolated security training lab",
        },
    )

    lab_id = created.json()["id"]

    response = client.get(f"/api/labs/{lab_id}")

    assert response.status_code == 200
    assert response.json()["id"] == lab_id


def test_unknown_lab_returns_404(client):
    response = client.get("/api/labs/nonexistent")

    assert response.status_code == 404


def test_invalid_lab_request(client):
    response = client.post(
        "/api/labs",
        json={
            "name": "AB",
            "prompt": "short",
            "difficulty": "invalid",
        },
    )

    assert response.status_code == 422


def test_delete_created_lab(client):
    created = client.post(
        "/api/labs",
        json={
            "name": "Temporary Lab",
            "prompt": "Create a temporary isolated training lab",
        },
    )

    lab_id = created.json()["id"]

    deleted = client.delete(f"/api/labs/{lab_id}")

    assert deleted.status_code == 200

    retrieved = client.get(f"/api/labs/{lab_id}")

    assert retrieved.status_code == 404


def test_delete_unknown_lab(client):
    response = client.delete("/api/labs/nonexistent")

    assert response.status_code == 404

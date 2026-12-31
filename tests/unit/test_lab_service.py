
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.app.database.base import Base
from backend.app.models import LabSession  # noqa: F401
from backend.app.services.lab_service import (
    create_lab,
    delete_lab,
    get_lab,
    list_labs,
    update_lab_status,
)


@pytest.fixture
def db_session(tmp_path):
    database_path = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{database_path}"
    )

    Base.metadata.create_all(bind=engine)

    with Session(engine) as session:
        yield session

    engine.dispose()


def test_create_and_get_lab(db_session):
    lab = create_lab(
        db_session,
        name="SQL Injection Training",
        prompt="Create an isolated SQL injection training lab",
    )

    assert lab.id is not None
    assert lab.status == "CREATED"

    retrieved = get_lab(db_session, lab.id)

    assert retrieved is not None
    assert retrieved.name == "SQL Injection Training"


def test_list_labs(db_session):
    create_lab(db_session, "Lab One", "Training scenario one")
    create_lab(db_session, "Lab Two", "Training scenario two")

    labs = list_labs(db_session)

    assert len(labs) == 2


def test_update_lab_status(db_session):
    lab = create_lab(
        db_session,
        "Test Lab",
        "Create a test scenario",
    )

    updated = update_lab_status(
        db_session,
        lab.id,
        "RUNNING",
    )

    assert updated is not None
    assert updated.status == "RUNNING"


def test_invalid_status(db_session):
    lab = create_lab(
        db_session,
        "Test Lab",
        "Create a test scenario",
    )

    with pytest.raises(ValueError):
        update_lab_status(db_session, lab.id, "INVALID")


def test_delete_created_lab(db_session):
    lab = create_lab(
        db_session,
        "Temporary Lab",
        "Create a temporary scenario",
    )

    lab_id = lab.id

    assert delete_lab(db_session, lab_id) is True
    assert get_lab(db_session, lab_id) is None


def test_cannot_delete_running_lab(db_session):
    lab = create_lab(
        db_session,
        "Active Lab",
        "Create an active scenario",
    )

    update_lab_status(db_session, lab.id, "RUNNING")

    with pytest.raises(ValueError):
        delete_lab(db_session, lab.id)


def test_empty_prompt_rejected(db_session):
    with pytest.raises(ValueError):
        create_lab(
            db_session,
            name="Invalid Lab",
            prompt="   ",
        )

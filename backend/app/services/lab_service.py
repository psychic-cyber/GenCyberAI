
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.lab import LabSession


ALLOWED_STATUSES = {
    "CREATED",
    "VALIDATING",
    "DEPLOYING",
    "RUNNING",
    "SIMULATING",
    "EVALUATING",
    "REPORT_READY",
    "STOPPING",
    "TERMINATED",
    "FAILED",
}


def create_lab(
    db: Session,
    name: str,
    prompt: str,
    difficulty: str = "beginner",
) -> LabSession:
    """Create a new lab session without deploying containers."""

    if not name.strip() or not prompt.strip():
        raise ValueError("Lab name and prompt cannot be empty.")

    lab = LabSession(
        name=name.strip(),
        prompt=prompt.strip(),
        difficulty=difficulty,
        status="CREATED",
    )

    db.add(lab)
    db.commit()
    db.refresh(lab)

    return lab


def get_lab(db: Session, lab_id: str) -> LabSession | None:
    """Retrieve a lab session by ID."""
    return db.get(LabSession, lab_id)


def list_labs(db: Session) -> list[LabSession]:
    """Return all lab sessions, newest first."""

    statement = select(LabSession).order_by(
        LabSession.created_at.desc()
    )

    return list(db.scalars(statement).all())


def update_lab_status(
    db: Session,
    lab_id: str,
    status: str,
) -> LabSession | None:
    """Update the lifecycle status of an existing lab."""

    if status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid lab status: {status}")

    lab = get_lab(db, lab_id)

    if lab is None:
        return None

    lab.status = status

    db.commit()
    db.refresh(lab)

    return lab


def delete_lab(db: Session, lab_id: str) -> bool:
    """Delete a database record for a lab session."""

    lab = get_lab(db, lab_id)

    if lab is None:
        return False

    # Only remove records for labs that were never deployed
    # or have already been terminated.
    if lab.status not in {"CREATED", "TERMINATED", "FAILED"}:
        raise ValueError(
            "Active labs must be stopped before deletion."
        )

    db.delete(lab)
    db.commit()

    return True

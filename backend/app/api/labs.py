
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database.session import get_db
from backend.app.models.schemas import (
    APIMessage,
    LabCreate,
    LabResponse,
)
from backend.app.services.lab_service import (
    create_lab,
    delete_lab,
    get_lab,
    list_labs,
)


router = APIRouter(
    prefix="/api/labs",
    tags=["Labs"],
)

DBSession = Annotated[Session, Depends(get_db)]


@router.post(
    "",
    response_model=LabResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_lab_endpoint(
    payload: LabCreate,
    db: DBSession,
):
    """Create a database record for a new training lab."""

    return create_lab(
        db=db,
        name=payload.name,
        prompt=payload.prompt,
        difficulty=payload.difficulty,
    )


@router.get(
    "",
    response_model=list[LabResponse],
)
def list_labs_endpoint(db: DBSession):
    """List all registered training labs."""

    return list_labs(db)


@router.get(
    "/{lab_id}",
    response_model=LabResponse,
)
def get_lab_endpoint(
    lab_id: str,
    db: DBSession,
):
    """Retrieve one training lab by ID."""

    lab = get_lab(db, lab_id)

    if lab is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lab not found",
        )

    return lab


@router.delete(
    "/{lab_id}",
    response_model=APIMessage,
)
def delete_lab_endpoint(
    lab_id: str,
    db: DBSession,
):
    """Delete an eligible lab database record."""

    lab = get_lab(db, lab_id)

    if lab is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lab not found",
        )

    # Only CREATED records can be deleted through this
    # endpoint until Docker lifecycle management is ready.
    if lab.status != "CREATED":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "Lab deletion requires verified Docker cleanup. "
                "Only CREATED records can currently be deleted."
            ),
        )

    delete_lab(db, lab_id)

    return APIMessage(
        message="Lab record deleted successfully"
    )

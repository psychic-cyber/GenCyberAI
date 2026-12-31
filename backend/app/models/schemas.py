
from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


Difficulty = Literal["beginner", "intermediate", "advanced"]


class LabCreate(BaseModel):
    """Validate requests for new lab sessions."""

    name: str = Field(
        min_length=3,
        max_length=150,
    )

    prompt: str = Field(
        min_length=10,
        max_length=2000,
    )

    difficulty: Difficulty = "beginner"


class LabResponse(BaseModel):
    """Represent a lab session in API responses."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    prompt: str
    difficulty: str
    status: str
    blueprint: dict[str, Any]
    container_count: int
    created_at: datetime
    updated_at: datetime


class LabStatusResponse(BaseModel):
    """Represent a lab lifecycle status."""

    id: str
    status: str
    message: str


class APIMessage(BaseModel):
    """Represent a general API response."""

    message: str

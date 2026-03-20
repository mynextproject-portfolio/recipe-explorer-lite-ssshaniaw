from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import List, Optional
from enum import Enum
import uuid

# Constants
MAX_TITLE_LENGTH = 200
MAX_INGREDIENTS = 50

class DifficultyLevel(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium" 
    HARD = "Hard"

class Recipe(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str 
    description: str
    # Dedicated cuisine field (separate from tags).
    # Schema/contract expects `cuisine`, not `cuisine_region`.
    cuisine: str = Field(
        default="Unspecified",
        max_length=120,
        # Backwards compatible input support.
        validation_alias="cuisine_region",
    )
    ingredients: List[str]
    instructions: List[str]
    tags: List[str] = Field(default_factory=list)
    difficulty: DifficultyLevel
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    @field_validator("instructions", mode="before")
    @classmethod
    def _normalize_instructions(cls, v):
        """
        Accept either:
        - list[str] (preferred)
        - single string where steps are separated by blank lines (`\\n\\n`)
        """
        if isinstance(v, str):
            normalized = v.replace("\r\n", "\n").strip()
            return [s.strip() for s in normalized.split("\n\n") if s and s.strip()]
        return v


class RecipeCreate(BaseModel):
    title: str
    description: str
    cuisine: str = Field(
        default="Unspecified",
        max_length=120,
        validation_alias="cuisine_region",
    )
    ingredients: List[str]
    instructions: List[str]
    tags: List[str] = Field(default_factory=list)
    difficulty: DifficultyLevel

    @field_validator("instructions", mode="before")
    @classmethod
    def _normalize_instructions(cls, v):
        if isinstance(v, str):
            normalized = v.replace("\r\n", "\n").strip()
            return [s.strip() for s in normalized.split("\n\n") if s and s.strip()]
        return v


class RecipeUpdate(BaseModel):
    title: str
    description: str
    cuisine: str = Field(
        default="Unspecified",
        max_length=120,
        validation_alias="cuisine_region",
    )
    ingredients: List[str]
    instructions: List[str]
    tags: List[str]
    difficulty: DifficultyLevel

    @field_validator("instructions", mode="before")
    @classmethod
    def _normalize_instructions(cls, v):
        if isinstance(v, str):
            normalized = v.replace("\r\n", "\n").strip()
            return [s.strip() for s in normalized.split("\n\n") if s and s.strip()]
        return v

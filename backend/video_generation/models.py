from math import ceil
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

Language = Literal["kk", "ru", "en"]
Note = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=8000)]


class Submission(BaseModel):
    model_config = ConfigDict(extra="forbid")
    submission_id: UUID
    language: Language
    note: Note


def estimate_seconds(narration: str) -> int:
    """Estimate a scene's speaking time at 150 words per minute."""
    return min(60, max(1, ceil(len(narration.split()) * 60 / 150)))


class SceneText(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, strict=True)
    title: str
    visual: str
    narration: str

    @field_validator("title", "visual", "narration")
    @classmethod
    def check_text(cls, value, info):
        limit = 100 if info.field_name == "title" else 600
        if not 1 <= len(value) <= limit:
            raise ValueError("Scene text is empty or too long")
        return value


class Scene(SceneText):
    seconds: int = Field(
        default_factory=lambda fields: estimate_seconds(fields["narration"]), ge=1, le=60
    )


class Script(BaseModel):
    model_config = ConfigDict(extra="forbid")
    scenes: list[SceneText]

    @field_validator("scenes")
    @classmethod
    def three_scenes(cls, value):
        if len(value) != 3:
            raise ValueError("Expected three scenes")
        return value


class Storyboard(Script):
    scenes: list[Scene]


class Edit(BaseModel):
    model_config = ConfigDict(extra="forbid")
    revision: int = Field(ge=1, strict=True)
    scene: Scene

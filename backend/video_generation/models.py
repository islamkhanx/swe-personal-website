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


class Scene(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, strict=True)
    title: str
    visual: str
    narration: str
    seconds: int

    @field_validator("title", "visual", "narration")
    @classmethod
    def check_text(cls, value, info):
        limit = 100 if info.field_name == "title" else 600
        if not 1 <= len(value) <= limit:
            raise ValueError("Scene text is empty or too long")
        return value

    @field_validator("seconds")
    @classmethod
    def check_duration(cls, value):
        if not 1 <= value <= 60:
            raise ValueError("Scene duration must be between 1 and 60 seconds")
        return value


class Storyboard(BaseModel):
    model_config = ConfigDict(extra="forbid")
    scenes: list[Scene]

    @field_validator("scenes")
    @classmethod
    def three_scenes(cls, value):
        if len(value) != 3:
            raise ValueError("Expected three scenes")
        return value


class Edit(BaseModel):
    model_config = ConfigDict(extra="forbid")
    revision: int = Field(ge=1, strict=True)
    scene: Scene

from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field, validator


class Entity(BaseModel):
    type: str
    start: int
    end: int
    score: float = Field(ge=0.0, le=1.0)
    text: str

    @validator("end")
    def end_must_follow_start(cls, v: int, values: dict):
        if "start" in values and v <= values["start"]:
            raise ValueError("end must be greater than start")
        return v


class DetectionResult(BaseModel):
    anonymized_text: str
    entities: List[Entity]

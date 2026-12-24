from typing import Literal
from pydantic import BaseModel, Field, field_validator

class ConceptCard(BaseModel):
    concept: str = Field(min_length=1, description="The name of the concept")
    one_line_definition: str = Field(min_length=1, description="A plain-English definition in at most 30 words.")
    analogy: str = Field(min_length=1, description="An everyday analogy that makes the idea click.")
    key_points: list[str] = Field(min_length=2, max_length=5,
                                  description="Between 2 and 5 short points a learner must remember.")
    common_misconception: str = Field(min_length=1, description="One thing beginners often get wrong.")
    difficulty: Literal["beginner", "intermediate", "advanced"]

    @field_validator("one_line_definition")
    @classmethod
    def definition_is_short(cls,value:str) -> str:
        if len(value.split()) > 40:
            raise ValueError("defintion is too long; keep it to one line")
        return value

    @field_validator("key_points")
    @classmethod
    def no_empty_points(cls, value: list[str]) -> list[str]:
        if any(not p.strip() for p in value):
            raise ValueError("key points must not be empty")
        return value
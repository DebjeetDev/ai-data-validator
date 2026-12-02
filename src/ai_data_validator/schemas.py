from typing import Any, Literal  # type:ignore

from pydantic import BaseModel, ConfigDict, Field, field_validator


class AIInputRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: int = Field(ge=1)
    prompt: str = Field(min_length=5)
    category: Literal["rag", "agent", "etl", "synthetic"]
    confidence_score: float = Field(ge=0, le=1)
    tags: list[str] = Field(default_factory=list)

    @field_validator("prompt", mode="before")
    @classmethod
    def stripe_prompt(cls, value: Any):
        if isinstance(value, str):
            return value.strip()
        return value

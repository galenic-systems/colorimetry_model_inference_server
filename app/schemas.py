import math
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class PredictRequest(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)

    model: str
    r: float = Field(ge=0, le=255)
    g: float = Field(ge=0, le=255)
    b: float = Field(ge=0, le=255)

    @model_validator(mode="after")
    def validate_rgb_precision(self) -> Self:
        for channel in ("r", "g", "b"):
            value = getattr(self, channel)
            if not math.isfinite(value) or round(value, 2) != value:
                raise ValueError(f"{channel} must have at most 2 decimal places")
        return self


class ModelResponse(BaseModel):
    key: str
    label: str
    unit: str | None
    available: bool
    reason: str | None


class PredictResponse(BaseModel):
    model: str
    label: str
    value: float
    unit: str | None


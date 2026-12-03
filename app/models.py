import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.utils.validation import check_is_fitted

from app.config import MODELS, MODELS_DIR

logger = logging.getLogger(__name__)


@dataclass
class ModelEntry:
    key: str
    label: str
    unit: str | None
    filename: str
    model: Any | None
    available: bool
    reason: str | None = None


class ModelRegistry:
    def __init__(self, models: dict[str, ModelEntry]) -> None:
        self.models = models

    @classmethod
    def discover(cls, models_dir: Path = MODELS_DIR) -> "ModelRegistry":
        if not models_dir.is_dir():
            raise FileNotFoundError(f"Models directory does not exist: {models_dir}")

        entries: dict[str, ModelEntry] = {}
        for path in sorted(models_dir.glob("*.joblib")):
            metadata = MODELS.get(path.name, {})
            key = metadata.get("key", path.stem)
            entry = ModelEntry(
                key=key,
                label=metadata.get("label", path.name),
                unit=metadata.get("unit"),
                filename=path.name,
                model=None,
                available=False,
            )
            try:
                model = joblib.load(path)
                check_is_fitted(model)
                if getattr(model, "n_features_in_", None) != 3:
                    raise ValueError("expected 3 input features")
                entry.model = model
                entry.available = True
                logger.info("Loaded model %s", path.name)
            except Exception as exc:
                entry.reason = str(exc) or exc.__class__.__name__
                logger.exception("Could not load model %s", path.name)
            entries[key] = entry

        return cls(entries)

    def list_models(self) -> list[ModelEntry]:
        return list(self.models.values())

    def predict(self, key: str, r: float, g: float, b: float) -> tuple[ModelEntry, float]:
        entry = self.models.get(key)
        if entry is None:
            raise KeyError(key)
        if not entry.available or entry.model is None:
            raise RuntimeError(entry.reason or "model is unavailable")

        features = [r, g, b]
        names = getattr(entry.model, "feature_names_in_", None)
        values = (
            pd.DataFrame([features], columns=names)
            if names is not None
            else np.asarray([features])
        )
        prediction = float(entry.model.predict(values)[0])
        return entry, prediction


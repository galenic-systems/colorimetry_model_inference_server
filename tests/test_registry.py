from pathlib import Path

import joblib
import pytest
from sklearn.ensemble import RandomForestRegressor

from app.models import ModelRegistry


def test_registry_loads_trained_models():
    registry = ModelRegistry.discover(Path("models"))

    assert registry.models["fe"].available
    assert registry.models["pb"].available


def test_unfitted_model_is_unavailable(tmp_path):
    joblib.dump(RandomForestRegressor(), tmp_path / "unfitted.joblib")

    entry = ModelRegistry.discover(tmp_path).models["unfitted"]

    assert not entry.available
    assert "not fitted" in entry.reason.lower()


def test_unknown_model_uses_filename_and_has_no_unit(tmp_path):
    model = RandomForestRegressor(n_estimators=1, random_state=1)
    model.fit([[0, 0, 0], [255, 255, 255]], [0, 1])
    joblib.dump(model, tmp_path / "custom_model.joblib")

    entry = ModelRegistry.discover(tmp_path).models["custom_model"]

    assert entry.available
    assert entry.label == "custom_model.joblib"
    assert entry.unit is None


def test_missing_models_directory_fails(tmp_path):
    with pytest.raises(FileNotFoundError):
        ModelRegistry.discover(tmp_path / "missing")


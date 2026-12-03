import os
from pathlib import Path

MODELS_DIR = Path(os.environ.get("MODELS_DIR", "./models"))

MODELS = {
    "fe_concentration_model.joblib": {
        "key": "fe",
        "label": "Iron (Fe)",
        "unit": "ppm",
    },
    "lead_concentration_model.joblib": {
        "key": "pb",
        "label": "Lead (Pb)",
        "unit": "ppm",
    },
}


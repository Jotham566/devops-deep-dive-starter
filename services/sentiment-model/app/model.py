from functools import lru_cache
from pathlib import Path

import joblib

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "model.joblib"


@lru_cache
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"{MODEL_PATH} not found. Run `python -m app.train` first.")
    return joblib.load(MODEL_PATH)


def predict(text: str) -> dict:
    model = load_model()
    label = model.predict([text])[0]
    confidence = float(max(model.predict_proba([text])[0]))
    return {"label": label, "confidence": round(confidence, 3)}

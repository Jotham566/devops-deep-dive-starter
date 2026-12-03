"""Train a small sentiment model and save it to model.joblib.

Run from services/sentiment-model: python -m app.train
"""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

SERVICE_ROOT = Path(__file__).resolve().parent.parent
DATA = SERVICE_ROOT / "data" / "reviews.csv"
MODEL = SERVICE_ROOT / "models" / "model.joblib"


def train(data_path: Path = DATA, model_path: Path = MODEL) -> Path:
    df = pd.read_csv(data_path)
    pipeline = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
            ("clf", LogisticRegression(max_iter=1000)),
        ]
    )
    pipeline.fit(df["text"], df["label"])
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, model_path)
    return model_path


if __name__ == "__main__":
    path = train()
    print(f"Saved model to {path}")

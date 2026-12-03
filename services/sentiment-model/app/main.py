from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.model import predict

app = FastAPI(title="Sentiment model service")


class Review(BaseModel):
    text: str = Field(min_length=1, max_length=500)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/predict")
def predict_sentiment(review: Review) -> dict:
    return predict(review.text)

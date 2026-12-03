import pytest

from app.model import MODEL_PATH
from app.train import train


@pytest.fixture(scope="session", autouse=True)
def trained_model():
    if not MODEL_PATH.exists():
        train()

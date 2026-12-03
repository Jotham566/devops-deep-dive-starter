# Architecture

```mermaid
flowchart LR
    client([Client]) -->|HTTP :3000| gateway
    subgraph compose [Docker Compose network]
        gateway[api-gateway<br/>Express] -->|POST http://sentiment-model:8000/predict| model[sentiment-model<br/>FastAPI]
    end
```

## Services

| Service | Path | Port | Endpoints |
|---|---|---|---|
| sentiment-model | `services/sentiment-model` | 8000 | `GET /health`, `POST /predict` |
| api-gateway | `services/api-gateway` | 3000 | `GET /health`, `GET /api/price`, `POST /api/sentiment` |

## How they connect

- The gateway reads the model's address from the `MODEL_URL` environment variable.
- Inside Docker Compose, a service's name is its hostname, so `MODEL_URL` is `http://sentiment-model:8000`.
- The model is trained from `data/reviews.csv` when the image is built, and saved to `models/model.joblib`.

## Pipeline

```mermaid
flowchart LR
    code[Code] --> pr[Pull request] --> test[Lint and test] --> build[Build image] --> scan[Scan] --> publish[Publish to GHCR]
    publish -.-> deploy[Deploy: your projects]
```

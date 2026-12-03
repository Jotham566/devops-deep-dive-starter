# Containers, CI/CD and GitHub Actions: starter repo

Starter code and labs for the deep dive session. Two small services work together: an API gateway that forwards requests to a sentiment model.

```mermaid
flowchart LR
    you([You]) -->|curl :3000| gateway[api-gateway<br/>Express, JavaScript]
    gateway -->|POST /predict| model[sentiment-model<br/>FastAPI + scikit-learn, Python]
```

## Repository layout

```text
.
├── services/                    # Everything that ships. One folder per service
│   ├── sentiment-model/         # Python: FastAPI sentiment model
│   │   ├── app/                 # Application code (API, model loading, training)
│   │   ├── data/                # Training data
│   │   ├── models/              # Trained model files (generated, not committed)
│   │   └── tests/
│   └── api-gateway/             # JavaScript: Express API gateway
│       ├── src/
│       └── test/
├── labs/                        # Session exercises, each with its own README
│   ├── warm-up-spot-the-bug/
│   ├── lab-1-containerise/
│   └── lab-2-ci/
├── solutions/                   # Reference answers, mirroring the repo's own paths
├── docs/                        # Architecture notes
├── .devcontainer/               # Codespaces setup: Python, Node and Docker preinstalled
└── Makefile                     # Common tasks: make help
```

Two rules keep this tidy as it grows:

- **A new service gets its own folder under `services/`**, with its own dependencies, tests and Dockerfile. Nothing service-specific goes in the root.
- **`solutions/` mirrors the real paths.** `solutions/services/sentiment-model/Dockerfile` is the answer for `services/sentiment-model/Dockerfile`, so you always know where a file belongs.

## Get started

1. On this repo's page, click **Use this template**, then **Create a new repository** under your own account.
2. In your new repo, click **Code**, then **Codespaces**, then **Create codespace on main**.

The codespace takes a few minutes the first time and installs everything for you. Then check it works:

```bash
make train test
```

## The session

| Exercise | Where | Time |
|---|---|---|
| Warm-up: spot the bugs | [labs/warm-up-spot-the-bug](labs/warm-up-spot-the-bug/) | 3 min |
| Lab 1: containerise a service | [labs/lab-1-containerise](labs/lab-1-containerise/) | 35 min |
| Lab 2: break the build | [labs/lab-2-ci](labs/lab-2-ci/) | 35 min |

Pick the track that matches what you use day to day: Python (`sentiment-model`) or JavaScript (`api-gateway`).

## Reference answers

| File | What it shows |
|---|---|
| `solutions/services/*/Dockerfile` | Layer caching, pinned base images and a non-root user |
| `solutions/compose.yaml` | Homework: both services running together. Copy it to the repo root, then `make up` |
| `solutions/.github/workflows/ci.yml` | Lint and test both services, then build and scan the images |
| `solutions/.github/workflows/publish.yml` | Publish versioned images to GitHub Container Registry on every merge to `main` |
| `solutions/.github/dependabot.yml` | Weekly dependency update pull requests |

## After the session

Deploying is left for your own projects. Once your images are in GitHub Container Registry, Render, Railway and Fly.io can all run them on a free tier.

Never put API keys or passwords in a Dockerfile or in your code. Use a `.env` file locally (it's in `.gitignore`) and GitHub Secrets in workflows.

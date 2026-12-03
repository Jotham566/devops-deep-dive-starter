# Assignment 3: run both services with Compose

**Time:** about 30 minutes
**Hand in:** a link to the commit that adds your `compose.yaml`
**Needs:** Dockerfiles for both services. Do assignment 1 on both tracks first, or copy the Dockerfile you didn't write from [`solutions/services/`](../../solutions/services/).

## What you'll learn

- How **Docker Compose** starts several containers with one command.
- How containers on the same Compose network find each other **by name**.

## Words you'll need

| Word | Meaning |
|---|---|
| Docker Compose | A tool that runs several containers together, described in one `compose.yaml` file |
| Service | One container in a Compose file. Here: `sentiment-model` and `api-gateway` |
| Network | Compose puts all the services on a private network. Inside it, each service's name works as its address |
| Environment variable | A setting passed to a program from outside its code. The gateway reads `MODEL_URL` to find the model |

## How the two services talk

```mermaid
flowchart LR
    you([You]) -->|localhost:3000| gateway[api-gateway]
    gateway -->|http://sentiment-model:8000/predict| model[sentiment-model]
```

You call the gateway. The gateway forwards your text to the model, using the address in `MODEL_URL`.

## Steps

### 1. Write compose.yaml

Copy [compose.yaml](compose.yaml) from this folder to the **root** of your repo, then fill in the TODOs.

```bash
cp assignments/03-run-both-with-compose/compose.yaml compose.yaml
```

### 2. Start both services

```bash
make up
```

This runs `docker compose up --build`: it builds both images and starts both containers. Leave it running.

### 3. Call the gateway

In a second terminal:

```bash
curl -X POST localhost:3000/api/sentiment -H "Content-Type: application/json" -d '{"text": "Great service and fast delivery"}'
```

You called the **gateway** on port 3000, but the answer came from the **model**. The request crossed from one container to the other.

### 4. Stop and commit

Stop with `Ctrl+C`, then run `make down`. Commit `compose.yaml` and push.

## Check your work

- [ ] `make up` starts both services without errors.
- [ ] The `curl` above returns a label and a word count.
- [ ] `MODEL_URL` uses the service name, not `localhost`.

## Stuck?

- **The gateway returns "model service unreachable".** Inside a container, `localhost` means that container itself, not your machine. Use the service name: `http://sentiment-model:8000`.
- **"port is already allocated".** Something else is using the port. Stop old containers with `docker ps` and `docker stop <id>`.

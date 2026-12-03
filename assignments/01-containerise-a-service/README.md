# Assignment 1: containerise a service

**Time:** about 45 minutes
**Hand in:** a link to the commit that adds your Dockerfile

## What you'll learn

- How to write a **Dockerfile**: the recipe that describes how to package your app.
- How to **build** an image from it, and **run** that image as a container.
- How to reach an app running inside a container from outside it, using **port mapping**.

## Words you'll need

| Word | Meaning |
|---|---|
| Image | A packaged, read-only copy of your app plus everything it needs to run: the runtime, libraries and files |
| Container | A running copy of an image. You can start many containers from one image |
| Dockerfile | A text file of instructions that Docker follows, top to bottom, to build an image |
| Port | A numbered "door" a program listens on for requests. The model listens on 8000, the gateway on 3000 |
| Port mapping | Connecting a port on your machine to a port inside the container, so requests can get in |

## Steps

### 1. Fill in the skeleton

Open the skeleton for your track. Each TODO tells you which instruction to write.

- Python: [sentiment-model.Dockerfile](sentiment-model.Dockerfile). Save your finished file as `services/sentiment-model/Dockerfile`.
- JavaScript: [api-gateway.Dockerfile](api-gateway.Dockerfile). Save your finished file as `services/api-gateway/Dockerfile`.

The instructions you'll use:

| Instruction | What it does |
|---|---|
| `FROM` | The starting image to build on, for example `python:3.12-slim` |
| `WORKDIR` | The folder inside the image where the next commands run |
| `COPY` | Copies files from your repo into the image |
| `RUN` | Runs a command while building, for example installing packages |
| `ENV` | Sets an environment variable inside the image |
| `USER` | Which user the app runs as. Use a normal user, not `root` |
| `EXPOSE` | Documents which port the app listens on |
| `CMD` | The command that starts the app when a container starts |

### 2. Build the image

Python:

```bash
docker build -t sentiment-model ./services/sentiment-model
```

JavaScript:

```bash
docker build -t api-gateway ./services/api-gateway
```

`docker build` reads the Dockerfile in that folder. `-t` gives the image a name (a "tag"), so you can refer to it later.

### 3. Run it

Python:

```bash
docker run --rm -p 8000:8000 sentiment-model
```

JavaScript:

```bash
docker run --rm -p 3000:3000 api-gateway
```

- `-p 8000:8000` maps port 8000 on your machine to port 8000 in the container. The first number is yours, the second is the container's.
- `--rm` deletes the container when you stop it, so old ones don't pile up.
- Stop it with `Ctrl+C`.

### 4. Call it

Open a second terminal (the **+** in the terminal panel) and run:

Python:

```bash
curl -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"text": "The rider was rude and late"}'
```

JavaScript:

```bash
curl "localhost:3000/api/price?amount=15000"
```

`curl` sends a request from the command line. You should get JSON back: a sentiment label, or a formatted price.

### 5. Commit and push

```bash
git add services
git commit -m "Add Dockerfile"
git push
```

Hand in the link to that commit.

## Check your work

- [ ] The image builds without errors.
- [ ] `curl` gets a JSON answer.
- [ ] Your Dockerfile copies the dependency file and installs it **before** copying the rest of the code (see "Layers and the build cache" in the slides).
- [ ] The app doesn't run as `root`.

## Stuck?

- **`curl` says "connection refused".** Either the app is listening on `127.0.0.1`, which only accepts requests from inside the container, or you forgot `-p`. The Python `CMD` needs `--host 0.0.0.0`.
- **`pip install` or `npm ci` fails during the build.** Check you copied the dependency file (`requirements.txt`, or `package.json` and `package-lock.json`) before running the install.
- **"Cannot find module" or "No module named app".** Check `WORKDIR` and what you copied.

## Going further

Run `docker history sentiment-model` (or `api-gateway`). Each line is a layer. Which one is biggest, and why?

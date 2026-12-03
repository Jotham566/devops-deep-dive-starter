# Lab 1: containerise a service (35 minutes, pairs)

1. Open the skeleton for your track and fill in the TODOs:
   - Python: [sentiment-model.Dockerfile](sentiment-model.Dockerfile), saved as `services/sentiment-model/Dockerfile`
   - JavaScript: [api-gateway.Dockerfile](api-gateway.Dockerfile), saved as `services/api-gateway/Dockerfile`
2. Build the image and run it.

Python:

```bash
docker build -t sentiment-model ./services/sentiment-model
docker run --rm -p 8000:8000 sentiment-model
```

JavaScript:

```bash
docker build -t api-gateway ./services/api-gateway
docker run --rm -p 3000:3000 api-gateway
```

3. Call it from a second terminal:

```bash
curl -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"text": "The rider was rude and late"}'
```

```bash
curl "localhost:3000/api/price?amount=15000"
```

**Stuck?** The two usual causes: the app listens on `127.0.0.1` instead of `0.0.0.0`, or the port isn't mapped with `-p`.

**Done early?** Run `docker history <image>` and find the biggest layer. Then try the other track.

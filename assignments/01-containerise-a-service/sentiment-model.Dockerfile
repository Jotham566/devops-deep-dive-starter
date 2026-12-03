# Assignment 1 (Python track): containerise the sentiment model service
# Save your finished file as services/sentiment-model/Dockerfile
# Instructions are explained in this folder's README

# TODO 1: start from a pinned Python base image (hint: python:3.12-slim)

# TODO 2: set the working directory to /app

# TODO 3: copy requirements.txt on its own, then install it with pip --no-cache-dir
#         Why on its own? Think about the layer cache.

# TODO 4: copy the rest of the code

# TODO 5: train the model inside the image (python -m app.train)

# TODO 6: create a non-root user and switch to it

# TODO 7: document the port (8000) and start uvicorn on 0.0.0.0:8000

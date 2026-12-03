# Assignment 1 (JavaScript track): containerise the API gateway
# Save your finished file as services/api-gateway/Dockerfile

# TODO 1: start from a pinned Node base image (hint: node:22-alpine)

# TODO 2: set NODE_ENV=production and the working directory to /app

# TODO 3: copy package.json and package-lock.json on their own, then run npm ci --omit=dev
#         Why on their own? Think about the layer cache.

# TODO 4: copy the src folder

# TODO 5: switch to the built-in non-root user (node)

# TODO 6: document the port (3000) and start the server

# Pin the base image so every build starts from the same place
FROM node:22-alpine

ENV NODE_ENV=production
WORKDIR /app

# Copy the dependency files first so this layer is cached until they change
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

# Then copy the code
COPY src ./src

# The node image ships with a non-root user called node
USER node

EXPOSE 3000
CMD ["node", "src/server.js"]

# Common tasks. Run `make help` to list them.
.PHONY: help install train test lint up down

MODEL_DIR := services/sentiment-model
GATEWAY_DIR := services/api-gateway

help: ## List available tasks
	@grep -E "^[a-z-]+:.*##" $(MAKEFILE_LIST) | awk -F ":.*## " '{printf "  %-10s %s\n", $$1, $$2}'

install: ## Install dependencies for both services
	pip install -r $(MODEL_DIR)/requirements-dev.txt
	cd $(GATEWAY_DIR) && npm ci

train: ## Train the sentiment model
	cd $(MODEL_DIR) && python -m app.train

test: ## Run all tests
	cd $(MODEL_DIR) && pytest
	cd $(GATEWAY_DIR) && npm test

lint: ## Lint both services
	cd $(MODEL_DIR) && ruff check .
	cd $(GATEWAY_DIR) && npm run lint

up: ## Run both services with Docker Compose (needs compose.yaml at the root)
	docker compose up --build

down: ## Stop the services
	docker compose down

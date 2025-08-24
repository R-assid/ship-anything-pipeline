.PHONY: dev test build run fmt lint

dev:
	uvicorn src.app.main:app --reload --port 8000

test:
	pytest -q

fmt:
	python -m pip install -q ruff
	ruff format src tests

lint:
	python -m pip install -q ruff bandit
	ruff check src
	bandit -q -r src

build:
	docker build -t ship-anything:local .

run:
	docker run -p 8000:8000 --env-file .env ship-anything:local

.PHONY: dev test install lint format

install:
	pip install -r requirements-dev.txt

dev:
	uvicorn app.main:app --reload

test:
	pytest -s -v

lint:
	ruff check .

format:
	ruff format .

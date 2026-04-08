.PHONY: install test lint

install:
	uv sync

test:
	uv run pytest tests/

lint:
	uv run mypy src/

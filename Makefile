# Author: Lukas Sofka

.PHONY: help setup play lint format type-check test check diagrams notebook clean
.DEFAULT_GOAL := help

setup:
	uv sync

play
	uv run scripts/random_game.py

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .
	uv run ruff check --fix .

type-check:
	uvx ty check

test:
	uv run pytest

check: lint type-check test

diagrams:
	design/export.sh

notebook:
	uv run jupyter lab

clean:
	rm -rf .pytest_cache .ruff_cache build dist
	find . -path ./.venv -prune -o -path ./.git -prune -o \
		\( -name __pycache__ -o -name .ipynb_checkpoints \) -type d -prune -exec rm -rf {} +
	find design -maxdepth 1 -type f \( -name '.$$*.bkp' -o -name '.$$*.dtmp' \) -delete

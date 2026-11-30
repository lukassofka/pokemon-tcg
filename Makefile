# Author: Lukas Sofka

.PHONY: help setup play lint format type-check test check diagrams notebook clean
.DEFAULT_GOAL := help

help: ## list all commands
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  make %-11s %s\n", $$1, $$2}'

setup: ## install Python and all dependencies required
	uv sync

play: ## plays one random game
	uv run scripts/random_game.py

lint: ## reports style problems
	uv run ruff check .
	uv run ruff format --check .

format: ## fixes the style problems
	uv run ruff format .
	uv run ruff check --fix .

type-check: ## checks type hints correctnes
	uvx ty check

test: ## run tests
	uv run pytest

check: lint type-check test

diagrams: ## exports all diagrams to png and svg format
	design/export.sh

notebook: ## opents jupytar lab
	uv run jupyter lab

clean: ## cleans the junk files
	rm -rf .pytest_cache .ruff_cache build dist
	find . -path ./.venv -prune -o -path ./.git -prune -o \
		\( -name __pycache__ -o -name .ipynb_checkpoints \) -type d -prune -exec rm -rf {} +
	find design -maxdepth 1 -type f \( -name '.$$*.bkp' -o -name '.$$*.dtmp' \) -delete

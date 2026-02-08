SHELL := /usr/bin/env bash

.PHONY: help setup lint test docs

help:
\t@echo "make setup  - create venv + install dev deps"
\t@echo "make lint   - run ruff + mypy"
\t@echo "make test   - run pytest"
\t@echo "make docs   - serve mkdocs"

setup:
\tpython -m venv .venv
\t. .venv/bin/activate && python -m pip install -U pip
\t. .venv/bin/activate && python -m pip install -e ".[dev]"

lint:
\t. .venv/bin/activate && ruff check .
\t. .venv/bin/activate && mypy src

test:
\t. .venv/bin/activate && pytest -q

docs:
\t. .venv/bin/activate && mkdocs serve

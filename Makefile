# Task Manager — Makefile for build automation
# Module: M02 documentation & build automation

PYTHON := python
PIP := pip

.PHONY: help install init-db run test coverage clean

help:
	@echo "Task Manager targets:"
	@echo "  make install   - install dependencies (pip install -r requirements.txt)"
	@echo "  make init-db   - create SQLite database and seed data"
	@echo "  make run       - start the Flask server on http://127.0.0.1:5000"
	@echo "  make test      - run the pytest test suite"
	@echo "  make coverage  - run tests with coverage report"
	@echo "  make clean     - remove database, caches and coverage output"

install:
	$(PIP) install -r requirements.txt

init-db:
	$(PYTHON) -c "from backend.app import create_app; create_app(); print('Database initialised.')"

run:
	$(PYTHON) run.py

test:
	$(PYTHON) -m pytest -v

coverage:
	$(PYTHON) -m pytest --cov=backend --cov-report=term-missing

clean:
	-rm -f taskmanager.db
	-rm -rf __pycache__ backend/__pycache__ tests/__pycache__
	-rm -rf .pytest_cache .coverage htmlcov

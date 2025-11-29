.PHONY: setup run test clean lint help

PYTHON := py -3.11
VENV := .venv
VENV_BIN := $(VENV)\Scripts

help:
	@echo "Kasparro Agentic FB Analyst - Build targets"
	@echo ""
	@echo "Available targets:"
	@echo "  make setup          Install dependencies in virtual environment"
	@echo "  make run            Run analysis (sample mode by default)"
	@echo "  make test           Run unit tests"
	@echo "  make lint           Run code quality checks"
	@echo "  make clean          Remove generated outputs and temp files"
	@echo "  make help           Show this message"

setup:
	@echo "Creating virtual environment..."
	$(PYTHON) -m venv $(VENV)
	@echo "Installing dependencies..."
	$(VENV_BIN)\pip install -r requirements.txt
	@echo "✓ Setup complete. Activate with: $(VENV_BIN)\Activate.ps1"

run:
	@echo "Running analysis (sample mode)..."
	$(PYTHON) run.py "Analyze ROAS drop"

test:
	@echo "Installing pytest..."
	$(PYTHON) -m pip install pytest > nul 2>&1
	@echo "Running tests..."
	$(PYTHON) -m pytest tests/ -v

lint:
	@echo "Installing flake8..."
	$(PYTHON) -m pip install flake8 > nul 2>&1
	@echo "Running linting checks..."
	$(PYTHON) -m flake8 src/ tests/ --max-line-length=120 --ignore=E501,W503

clean:
	@echo "Cleaning output artifacts..."
	@if exist reports\insights.json del reports\insights.json
	@if exist reports\creatives.json del reports\creatives.json
	@if exist reports\report.md del reports\report.md
	@echo "Cleaning Python cache..."
	@for /d /r . %d in (__pycache__) do @if exist "%d" rmdir /s /q "%d"
	@for /r . %f in (*.pyc) do @if exist "%f" del "%f"
	@echo "✓ Clean complete"

.DEFAULT_GOAL := help

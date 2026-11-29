.DEFAULT_GOAL := check

UV ?= uv
NODE ?= node
PYTHON_PACKAGE := alcohol_calculator
JS_TESTS := tests/js

.PHONY: install test test-js coverage lint format format-check typecheck security complexity check

install: ## Install runtime and development dependencies
	$(UV) sync

test: ## Run the Python test suite
	$(UV) run pytest

test-js: ## Run the browser calculator tests
	$(NODE) --test $(JS_TESTS)

coverage: ## Run tests with a coverage report (fails below 90%)
	$(UV) run pytest --cov=$(PYTHON_PACKAGE) --cov-report=term-missing

lint: ## Run Ruff and Pylint
	$(UV) run ruff check .
	$(UV) run pylint $(PYTHON_PACKAGE) tests

format: ## Format the code with Ruff
	$(UV) run ruff format .

format-check: ## Check formatting without changing files
	$(UV) run ruff format --check .

typecheck: ## Run mypy in strict mode
	$(UV) run mypy .

security: ## Run Bandit security checks
	$(UV) run bandit -c pyproject.toml -r $(PYTHON_PACKAGE)

complexity: ## Report cyclomatic complexity and maintainability index
	$(UV) run radon cc $(PYTHON_PACKAGE) -s -a
	$(UV) run radon mi $(PYTHON_PACKAGE) -s

check: format-check lint typecheck security coverage test-js ## Run every quality gate

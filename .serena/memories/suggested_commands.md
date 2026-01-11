# Suggested Commands

## Running the Application
```bash
uv run python main.py
```

## Testing
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src --cov-report=term-missing
```

## Linting and Formatting
```bash
# Check for linting issues
ruff check .

# Fix linting issues automatically
ruff check --fix .

# Format code
ruff format .
```

## Type Checking
```bash
mypy .
```

## Check Project Initialization
```bash
./check_init.sh
```
(Note: This script was mentioned in the user's initial instructions context)

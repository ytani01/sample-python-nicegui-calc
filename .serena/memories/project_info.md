# Project Information: NiceGUI Calculator

## Purpose
A modern web-based calculator application built with Python 3.13 and NiceGUI. It serves as a learning sample project demonstrating modern Python development practices.

## Tech Stack
- **Core:** Python 3.13
- **UI Framework:** NiceGUI (based on Quasar and Vue.js)
- **Dependency Management:** uv
- **Logging:** Loguru
- **Testing:** Pytest
- **Linting & Formatting:** Ruff
- **Type Checking:** Mypy
- **CI/CD Tools:** pre-commit

## Project Structure
- `main.py`: Application entry point.
- `src/`: Source code.
  - `calculator.py`: Core calculation logic.
- `tests/`: Test suite.
  - `test_calculator.py`: Logic tests.
  - `test_ui.py`: UI component tests.
- `conductor/`: Project management documents (plans, tech stack, style guides).
- `pyproject.toml`: Project configuration and dependencies.

## Style and Conventions
- Follows **Google Python Style Guide**.
- Uses **snake_case** for modules, functions, methods, and variables.
- Uses **PascalCase** for classes.
- Uses **ALL_CAPS_WITH_UNDERSCORES** for constants.
- Strong emphasis on **type annotations**.
- **Docstrings:** Google format (Summary, Args, Returns, Raises).
- **Commit Messages:** Conventional Commits (`feat:`, `fix:`, etc.).
- **TDD:** Write failing tests before implementation.
- **Coverage:** Aim for >80% code coverage.

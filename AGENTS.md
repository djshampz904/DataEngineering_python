# AI Agent Guidelines

## Build & Test
- **Run All Tests**: `pytest Log_analyzer/tests`
- **Run Single Test**: `pytest Log_analyzer/tests/test_parser.py::test_name`
- **Linting**: Use `ruff check .` or `flake8`.
- **Formatting**: `ruff format` or `black` (4 spaces, defaults).

## Code Style & Conventions
- **Language**: Python 3 (focus on `asyncio` and `aiofiles` for I/O).
- **Naming**: `snake_case` for variables/functions; `PascalCase` for classes.
- **Indentation**: 4 spaces. No tabs.
- **Imports**: Standard library -> Third party -> Local application.
- **Type Hints**: Recommended for new code, though currently sparse.
- **Paths**: Always use absolute paths or `pathlib`. Resolve relative to repo root.

## Architecture
- **Structure**: Source code in `Log_analyzer/log_analyzer/`.
- **Async**: Heavy use of async/await patterns for file processing.
- **Dependencies**: Core deps include `aiofiles` and `pytest`.

# Contributing

Thanks for considering a contribution to tabulint.

## Before opening a pull request

1. Check existing issues to avoid duplicating work.
2. For a significant change, open an issue first to discuss the approach.
3. Keep changes focused and include tests for bug fixes or new behavior.
4. Update documentation when user-facing behavior changes.

## Local setup

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Pull requests

Please explain:
- what problem the change solves
- what behavior changed
- how you tested it

Be respectful and constructive in reviews. Small documentation and test improvements are welcome too.

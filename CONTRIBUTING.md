# Contributing to tabulint

Thank you for considering a contribution.

## Ways to contribute

- Report a reproducible bug.
- Suggest a focused feature.
- Improve examples or documentation.
- Add tests for edge cases.
- Submit a code change.

## Before starting

For larger changes, open an issue first so the scope can be discussed. Check existing issues and pull requests to avoid duplicated work.

## Pull request expectations

- Keep each pull request focused.
- Explain the user problem being solved.
- Include tests for bug fixes and new behavior where practical.
- Update documentation when behavior or commands change.
- Be respectful in reviews and discussions.

## Development checks

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

Please do not submit generated files, credentials, private data, or unrelated formatting changes.

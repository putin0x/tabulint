# tabulint

A lightweight, dependency-free Python command-line tool for finding common data-quality issues in CSV files.

`tabulint` helps catch structural problems in CSV files before they enter a spreadsheet, database, or data pipeline.

## What it checks

- Duplicate column names
- Rows with too many or too few fields
- Completely empty rows
- Duplicate data rows
- Columns that contain no values

## Quick start

Clone the repository:

```bash
git clone https://github.com/putin0x/tabulint.git
cd tabulint
python -m pip install -e .
```

Check a file:

```bash
tabulint examples/customers.csv
```

Use a semicolon delimiter:

```bash
tabulint examples/customers.csv --delimiter ";"
```

Get JSON output for scripts:

```bash
tabulint examples/customers.csv --json
```

Treat warnings as failures in automation:

```bash
tabulint examples/customers.csv --strict
```

## Example

Input:

```csv
id,name,email
1,Ada,ada@example.com
2,Grace,
2,Grace,
3,Lin
```

The checker reports the row with a missing field and the repeated data row.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Project principles

- **Small scope:** focus on common CSV quality checks.
- **No runtime dependencies:** use Python's standard library.
- **Readable output:** make problems easy to understand.
- **Automation-friendly:** provide stable exit codes and JSON output.

## Contributing

Bug reports, tests, documentation improvements, and focused feature proposals are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Project status

Early-stage project. The feature set and command-line interface may evolve. Please report bugs and share practical use cases through GitHub Issues.

## Roadmap

- [ ] Configurable checks
- [ ] Tab-separated file examples
- [ ] More malformed-input test cases
- [ ] GitHub Actions usage documentation
- [ ] Streaming mode for large files

## License

MIT. See [LICENSE](LICENSE).

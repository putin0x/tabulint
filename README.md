# tabulint

**A small, practical CSV quality checker for the command line.**

`tabulint` scans CSV files and reports common data-quality problems before they cause trouble downstream:

- duplicate column names
- rows with too many or too few fields
- completely empty rows
- duplicate data rows
- columns that are entirely empty

It is designed to be predictable, dependency-free, and easy to use in scripts and CI.

## Install

For development:

```bash
git clone https://github.com/YOUR-USERNAME/tabulint.git
cd tabulint
python -m pip install -e ".[dev]"
```

## Quick start

```bash
tabulint data/customers.csv
```

Example output:

```text
data/customers.csv
  ERROR  line 4: expected 3 fields, found 4
  WARN   duplicate row first seen at line 2
  WARN   column 'phone' is entirely empty

Summary: 1 error, 2 warnings
```

Use a non-zero exit code when errors are found:

```bash
tabulint data/customers.csv
echo $?
```

## Options

```bash
tabulint --help
tabulint data.csv --delimiter ";"
tabulint data.csv --strict
tabulint data.csv --json
```

- `--delimiter`: set the one-character field delimiter.
- `--strict`: treat warnings as errors for the exit code.
- `--json`: print machine-readable JSON.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Project status

This is an early-stage open-source project. Contributions, bug reports, tests, and documentation improvements are welcome. Please check [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap

- [ ] Add configurable checks
- [ ] Add support for tab-separated files
- [ ] Add GitHub Actions examples
- [ ] Add streaming mode for very large files
- [ ] Publish package after the API and tests stabilize

## License

MIT. See [LICENSE](LICENSE).

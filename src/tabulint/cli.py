"""Command-line interface."""

from __future__ import annotations

import argparse
import csv
import json
import sys

from tabulint.checker import check_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tabulint",
        description="Find common data-quality problems in CSV files.",
    )
    parser.add_argument("file", help="CSV file to inspect")
    parser.add_argument("--delimiter", default=",", help="one-character delimiter")
    parser.add_argument("--strict", action="store_true",
                        help="return a failing exit code when warnings are present")
    parser.add_argument("--json", action="store_true", help="print JSON output")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        report = check_file(args.file, delimiter=args.delimiter)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:  # noqa: F821
        print(f"tabulint: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({
            "path": report.path,
            "rows_checked": report.rows_checked,
            "columns_checked": report.columns_checked,
            "errors": report.errors,
            "warnings": report.warnings,
            "issues": [issue.to_dict() for issue in report.issues],
        }, indent=2))
    else:
        print(report.path)
        for issue in report.issues:
            location = f"line {issue.line}: " if issue.line is not None else ""
            print(f"  {issue.severity:<5} {location}{issue.message}")
        print(
            f"\nSummary: {report.errors} error(s), "
            f"{report.warnings} warning(s), "
            f"{report.rows_checked} data row(s) checked"
        )

    if report.errors or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

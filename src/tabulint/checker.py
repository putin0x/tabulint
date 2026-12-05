"""CSV validation logic for tabulint."""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List, Optional


@dataclass(frozen=True)
class Issue:
    severity: str
    code: str
    message: str
    line: Optional[int] = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Report:
    path: str
    rows_checked: int
    columns_checked: int
    issues: List[Issue]

    @property
    def errors(self) -> int:
        return sum(issue.severity == "ERROR" for issue in self.issues)

    @property
    def warnings(self) -> int:
        return sum(issue.severity == "WARN" for issue in self.issues)

    @property
    def passed(self) -> bool:
        return self.errors == 0


def check_file(
    path: str | Path,
    delimiter: str = ",",
    encoding: str = "utf-8-sig",
) -> Report:
    """Check a delimited text file and return a report.

    The first row is treated as the header. Physical line numbers are reported
    as read by Python's CSV reader.
    """
    file_path = Path(path)
    issues: List[Issue] = []

    if len(delimiter) != 1:
        raise ValueError("delimiter must be exactly one character")

    with file_path.open("r", newline="", encoding=encoding) as handle:
        reader = csv.reader(handle, delimiter=delimiter)
        try:
            header = next(reader)
        except StopIteration:
            return Report(str(file_path), 0, 0, [
                Issue("ERROR", "empty_file", "file is empty")
            ])

        if not header:
            issues.append(Issue("ERROR", "empty_header", "header row is empty", 1))

        normalized = [name.strip() for name in header]
        seen_headers = set()
        for name in normalized:
            if name in seen_headers:
                issues.append(Issue(
                    "ERROR", "duplicate_header",
                    f"duplicate column name {name!r}", 1
                ))
            seen_headers.add(name)

        width = len(header)
        nonempty_columns = [False] * width
        seen_rows = {}
        rows_checked = 0

        for row in reader:
            rows_checked += 1
            line = reader.line_num

            if not row or all(not value.strip() for value in row):
                issues.append(Issue("WARN", "empty_row", "row is completely empty", line))
                continue

            if len(row) != width:
                issues.append(Issue(
                    "ERROR", "field_count",
                    f"expected {width} fields, found {len(row)}", line
                ))

            for index, value in enumerate(row[:width]):
                if value.strip():
                    nonempty_columns[index] = True

            key = tuple(row)
            if key in seen_rows:
                issues.append(Issue(
                    "WARN", "duplicate_row",
                    f"duplicate row first seen at line {seen_rows[key]}", line
                ))
            else:
                seen_rows[key] = line

        for index, has_value in enumerate(nonempty_columns):
            if not has_value:
                name = header[index] if index < len(header) else str(index + 1)
                issues.append(Issue(
                    "WARN", "empty_column",
                    f"column {name!r} is entirely empty"
                ))

    return Report(str(file_path), rows_checked, width, issues)

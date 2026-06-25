"""Serialize generated records to CSV, JSON, or SQL INSERT statements."""

from __future__ import annotations

import csv
import io
import json


def to_csv(records: list[dict], fields: list[str] | None = None) -> str:
    if not records:
        return ""
    fields = fields or list(records[0].keys())
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)
    return out.getvalue()


def to_json(records: list[dict], indent: int = 2) -> str:
    return json.dumps(records, ensure_ascii=False, indent=indent)


def to_sql(records: list[dict], table: str = "mock_data", fields: list[str] | None = None) -> str:
    if not records:
        return ""
    fields = fields or list(records[0].keys())
    cols = ", ".join(fields)
    lines = []
    for rec in records:
        # Single-quote values and escape embedded quotes (sufficient for test data).
        vals = ", ".join("'" + str(rec[f]).replace("'", "''") + "'" for f in fields)
        lines.append(f"INSERT INTO {table} ({cols}) VALUES ({vals});")
    return "\n".join(lines)

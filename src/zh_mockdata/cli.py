"""Command-line interface.

    python -m zh_mockdata --rows 1000 --fields name,phone,id_card --format csv -o out.csv
    python -m zh_mockdata --list-fields
"""

from __future__ import annotations

import argparse
import sys

from zh_mockdata import export
from zh_mockdata.mock import MockData


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zh-mockdata", description="Generate realistic Chinese mock/test data."
    )
    parser.add_argument("--rows", type=int, default=10, help="number of records (default 10)")
    parser.add_argument(
        "--fields",
        default="name,gender,phone,id_card,email,address",
        help="comma-separated field names (see --list-fields)",
    )
    parser.add_argument("--format", choices=["csv", "json", "sql"], default="csv")
    parser.add_argument("--output", "-o", default=None, help="output file (default: stdout)")
    parser.add_argument("--seed", type=int, default=None, help="seed for reproducible output")
    parser.add_argument("--table", default="mock_data", help="table name for --format sql")
    parser.add_argument(
        "--list-fields", action="store_true", help="print available field names and exit"
    )
    args = parser.parse_args(argv)

    if args.list_fields:
        print("\n".join(MockData.fields()))
        return 0

    fields = [f.strip() for f in args.fields.split(",") if f.strip()]
    unknown = [f for f in fields if f not in MockData.fields()]
    if unknown:
        parser.error(f"unknown field(s): {unknown}. Run with --list-fields to see options.")

    records = MockData(seed=args.seed).records(args.rows, fields)
    if args.format == "csv":
        text = export.to_csv(records, fields)
    elif args.format == "json":
        text = export.to_json(records)
    else:
        text = export.to_sql(records, table=args.table, fields=fields)

    if args.output:
        with open(args.output, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        print(f"wrote {len(records)} rows to {args.output}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

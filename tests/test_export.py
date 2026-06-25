import csv
import io
import json

from zh_mockdata import MockData
from zh_mockdata.export import to_csv, to_json, to_sql

_FIELDS = ["name", "phone", "id_card"]


def _records():
    return MockData(seed=7).records(5, _FIELDS)


def test_csv_roundtrips():
    text = to_csv(_records(), _FIELDS)
    rows = list(csv.DictReader(io.StringIO(text)))
    assert len(rows) == 5
    assert list(rows[0].keys()) == _FIELDS


def test_json_is_valid():
    data = json.loads(to_json(_records()))
    assert len(data) == 5
    assert set(data[0]) == set(_FIELDS)


def test_sql_inserts():
    text = to_sql(_records(), table="users", fields=_FIELDS)
    lines = text.splitlines()
    assert len(lines) == 5
    assert lines[0].startswith("INSERT INTO users (name, phone, id_card) VALUES (")


def test_empty_records():
    assert to_csv([]) == ""
    assert to_sql([]) == ""

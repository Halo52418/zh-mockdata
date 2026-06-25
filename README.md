<!-- sync:langtoggle -->
**English** | [简体中文](README.zh-CN.md)

<!-- sync:title -->
# zh-mockdata

<!-- sync:tagline -->
> Realistic **Chinese (中文)** mock/test data — names, phones, ID cards, addresses, companies — with **correct checksums**, **zero dependencies**, and **reproducible** output. Generate a fixture in one line.

<!-- sync:demo -->
## Demo

```console
$ zh-mockdata --rows 5 --seed 42 --fields name,gender,phone,id_card,bank_card,uscc

name,gender,phone,id_card,bank_card,uscc
梁芳,女,18732181960,110101195805292232,6217008386379407,91440103NDA846YQA3
张静桂,女,18807816184,210102198206125911,6217000341316475,935001035BB6M8NXMT
张雪,男,15876483503,110105197804204100,6228483953767242,933101157PHH8PJDW5
胡杰强,女,13901226916,610113200306184795,6225888018451462705,93320106GQ5GX3UL95
何磊,女,15888095701,50010319770803245X,6222029117182277,9336010258GUKDY6XR
```

<!-- TODO(maintainer): record docs/demo.gif of the CLI and put it above the fold. -->

<!-- sync:badges -->
[![CI](https://github.com/Halo52418/zh-mockdata/actions/workflows/ci.yml/badge.svg)](https://github.com/Halo52418/zh-mockdata/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

<!-- sync:why -->
## Why this exists

Building or testing a data pipeline, a database, or a backend almost always needs
**realistic Chinese test data** — but most generators emit random digits that fail
validation the moment your code checks an ID-card or bank-card checksum. `zh-mockdata`
generates data that is actually **valid**: ID cards pass the GB 11643 check digit,
bank cards pass Luhn, unified social credit codes pass the GB 32100 check. It is
dependency-free and seedable, so your fixtures reproduce exactly in CI.

<!-- sync:features -->
## Features

| | |
| --- | --- |
| **Valid, not just well-shaped** | ID card (GB 11643), bank card (Luhn), USCC (GB 32100) carry real checksums. |
| **Reproducible** | `MockData(seed=42)` produces identical data everywhere — perfect for test fixtures. |
| **Zero dependencies** | Pure standard library. `pip install` is instant; nothing to download. |
| **13 fields** | name, gender, phone, id_card, email, address, company, bank_card, uscc, date, datetime, ipv4, plate. |
| **CSV / JSON / SQL out** | Pipe to a file or stdout; generate ready-to-run `INSERT` statements. |
| **Library + CLI** | Use it in tests via `from zh_mockdata import MockData`, or from the shell. |

<!-- sync:quickstart -->
## Quickstart

```bash
pip install -e .          # zero runtime dependencies
```

As a library (e.g. in pytest fixtures):

```python
from zh_mockdata import MockData

m = MockData(seed=42)
m.name()          # '梁芳'
m.id_card()       # '110101195805292232'  (valid check digit)
rows = m.records(1000, ["name", "phone", "id_card", "address"])
```

From the command line:

```bash
zh-mockdata --rows 1000 --fields name,phone,id_card --format csv -o users.csv
zh-mockdata --rows 100 --format sql --table users
zh-mockdata --list-fields
```

<!-- sync:fields -->
## Available fields

| field | example | valid? |
| --- | --- | --- |
| `name` | 张伟 | — |
| `gender` | 男 / 女 | — |
| `phone` | 13901226916 | real carrier prefix |
| `id_card` | 110105197804204100 | ✅ GB 11643 check digit |
| `bank_card` | 6228483953767242 | ✅ Luhn |
| `uscc` | 91440103NDA846YQA3 | ✅ GB 32100 check char |
| `email` / `address` / `company` | … | — |
| `date` / `datetime` / `ipv4` / `plate` | … | — |

<!-- sync:api -->
## API

- `MockData(seed=None)` — construct a generator; pass a seed for reproducibility.
- `m.<field>()` — generate one value (e.g. `m.phone()`).
- `m.record(fields)` — a dict for the given field list.
- `m.records(n, fields)` — `n` such dicts.
- `MockData.fields()` — the list of supported field names.
- `zh_mockdata.export.to_csv / to_json / to_sql` — serialize records.

<!-- sync:validity -->
## On validity (and what it is *not*)

The checksums are real and computed from the published national standards, so the
data passes format **and** checksum validation. It is **synthetic**: numbers are
randomly generated within valid ranges and do **not** correspond to real people,
accounts, or registered companies. Use it for tests, demos, and load data — never
to impersonate a real identity.

<!-- sync:contributing -->
## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New fields and larger reference pools are
welcome as long as they stay dependency-free and any "valid" claim is backed by a
checksum test.

<!-- sync:credits -->
## Credits

Checksum algorithms follow the public national standards (GB 11643-1999, GB
32100-2015) and ISO 7812 (Luhn). See [CREDITS.md](CREDITS.md).

<!-- sync:license -->
## License

[Apache-2.0](LICENSE).

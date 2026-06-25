# Credits & Acknowledgements

`zh-mockdata` implements public, standard checksum algorithms in plain Python.
Nothing here is copied from another library; the algorithms are implemented from
their published specifications.

## Standards implemented

- **Resident ID card check digit** — GB 11643-1999, which uses the ISO 7064
  MOD 11-2 scheme. See [`checksum.idcard_check_digit`](src/zh_mockdata/checksum.py).
- **Bank card check digit** — the Luhn algorithm (ISO/IEC 7812-1).
  See [`checksum.luhn_check_digit`](src/zh_mockdata/checksum.py).
- **Unified Social Credit Code check char** — GB 32100-2015, MOD 31-3.
  See [`checksum.uscc_check_char`](src/zh_mockdata/checksum.py).

## Reference data

Surnames, region codes, and other pools are common-knowledge reference data,
hand-curated and kept small. Administrative-division codes are real so generated ID
cards carry a plausible, valid prefix.

## Prior art

The library/CLI shape is inspired by general-purpose fakers such as
[Faker](https://github.com/joke2k/faker) (which also has a `zh_CN` locale), but
shares no code. The differentiator here is checksum-valid Chinese identifiers with a
zero-dependency, reproducible core.

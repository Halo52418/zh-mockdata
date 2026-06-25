# Changelog

All notable changes are documented here, following
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-06-25

### Added
- `MockData` generator with 13 fields (name, gender, phone, id_card, email,
  address, company, bank_card, uscc, date, datetime, ipv4, plate), seedable for
  reproducible output.
- Checksum-valid identifiers: ID card (GB 11643), bank card (Luhn), unified social
  credit code (GB 32100), each covered by tests against known vectors.
- CSV / JSON / SQL exporters and a `zh-mockdata` CLI.
- Zero runtime dependencies, tests, ruff, Dockerfile, GitHub Actions CI, and a
  bilingual README with a structural sync check.

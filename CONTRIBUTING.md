# Contributing to zh-mockdata

Thanks for your interest! Two rules keep this project trustworthy and small.

## Project principles

1. **Zero runtime dependencies.** The core must stay pure standard library so
   `pip install` is instant and output is deterministic. Optional extras are fine;
   adding a core dependency is not.
2. **"Valid" must be tested.** If a field claims to carry a valid checksum (ID card,
   bank card, USCC, …), it must have a test that verifies the checksum against the
   published algorithm. No unverified validity claims.

## Development setup

```bash
pip install -e ".[dev]"
make test          # pytest
make lint          # ruff
make readme-sync   # both READMEs must stay structurally in sync
make demo          # eyeball some sample output
```

CI runs lint + README sync + tests on Python 3.9 / 3.11 / 3.12 and smoke-runs the CLI.

## Adding a field or reference data

- New fields: add a method on `MockData`, register it in `_FIELDS`, and add a test.
- Larger reference pools (more surnames, regions, etc.) are welcome; cite the source
  if the data is not common knowledge, and keep it modest in size.

## Commits

Small, descriptive commits, your own messages. By contributing you agree your work
is licensed under the repository's Apache-2.0 license.

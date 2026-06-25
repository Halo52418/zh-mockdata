# Security Policy

## Reporting a vulnerability

`zh-mockdata` runs locally and has no network service, so its attack surface is
small. If you find a security issue (for example, unsafe handling of an output
path), please report it **privately**:

- Open a [GitHub private security advisory](https://github.com/Halo52418/zh-mockdata/security/advisories/new).
  This keeps the report private and notifies the maintainer directly.

Please do **not** open a public issue for an undisclosed vulnerability.

## A note on the data

The generated identifiers are **synthetic** — random values within valid ranges
with correct checksums. They do not correspond to real people, accounts, or
companies, and must not be used to impersonate a real identity.

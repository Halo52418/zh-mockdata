"""The :class:`MockData` generator — a small Faker-like facade.

Every value comes from a seeded :class:`random.Random`, so ``MockData(seed=42)``
reproduces the same data on every machine. Identifier fields (``id_card``,
``bank_card``, ``uscc``) carry valid checksums via :mod:`zh_mockdata.checksum`.
"""

from __future__ import annotations

import random
from datetime import date as _date
from datetime import timedelta

from zh_mockdata import checksum, data
from zh_mockdata.checksum import _USCC_CHARSET as _USCC_CHARS


class MockData:
    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)

    # --- atomic fields -------------------------------------------------------

    def name(self) -> str:
        r = self._rng
        surname = r.choice(data.SURNAMES)
        given = "".join(r.choice(data.GIVEN_CHARS) for _ in range(r.choice([1, 2])))
        return surname + given

    def gender(self) -> str:
        return self._rng.choice(["男", "女"])

    def phone(self) -> str:
        r = self._rng
        return r.choice(data.MOBILE_PREFIXES) + "".join(str(r.randint(0, 9)) for _ in range(8))

    def _birth_date(self, start_year: int = 1950, end_year: int = 2005) -> _date:
        r = self._rng
        start = _date(start_year, 1, 1)
        span = (_date(end_year, 12, 31) - start).days
        return start + timedelta(days=r.randint(0, span))

    def id_card(self) -> str:
        r = self._rng
        region = r.choice(data.REGIONS)[0]
        birth = self._birth_date()
        seq = r.randint(0, 999)
        first17 = f"{region}{birth:%Y%m%d}{seq:03d}"
        return first17 + checksum.idcard_check_digit(first17)

    def email(self) -> str:
        r = self._rng
        local = "".join(
            r.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(r.randint(6, 10))
        )
        return f"{local}@{r.choice(data.EMAIL_DOMAINS)}"

    def address(self) -> str:
        r = self._rng
        _, province, city, district = r.choice(data.REGIONS)
        parts = [province]
        if city != province:
            parts.append(city)
        parts.append(district)
        street = r.choice(data.STREET_NAMES) + r.choice(data.STREET_SUFFIX)
        return f"{''.join(parts)}{street}{r.randint(1, 999)}号"

    def company(self) -> str:
        r = self._rng
        city = r.choice(data.REGIONS)[2]
        return (
            f"{city}{r.choice(data.COMPANY_FONT)}"
            f"{r.choice(data.COMPANY_INDUSTRY)}{r.choice(data.COMPANY_SUFFIX)}"
        )

    def bank_card(self) -> str:
        r = self._rng
        bin_ = r.choice(data.BANK_BINS)
        length = r.choice([16, 19])
        body = bin_ + "".join(str(r.randint(0, 9)) for _ in range(length - len(bin_) - 1))
        return body + checksum.luhn_check_digit(body)

    def uscc(self) -> str:
        r = self._rng
        # char1: registration dept (9 = enterprise); char2: org category;
        # chars 3-8: region code; chars 9-17: org identifier.
        region = r.choice(data.REGIONS)[0]
        org = "".join(r.choice(_USCC_CHARS) for _ in range(9))
        first17 = f"9{r.choice('123')}{region}{org}"
        return first17 + checksum.uscc_check_char(first17)

    def date(self, start_year: int = 2000, end_year: int = 2025) -> str:
        return self._birth_date(start_year, end_year).isoformat()

    def datetime(self, start_year: int = 2000, end_year: int = 2025) -> str:
        r = self._rng
        d = self._birth_date(start_year, end_year)
        hh, mm, ss = r.randint(0, 23), r.randint(0, 59), r.randint(0, 59)
        return f"{d.isoformat()} {hh:02d}:{mm:02d}:{ss:02d}"

    def ipv4(self) -> str:
        r = self._rng
        return ".".join(str(r.randint(1, 254)) for _ in range(4))

    def plate(self) -> str:
        r = self._rng
        tail = "".join(r.choice("0123456789" + data.PLATE_LETTERS) for _ in range(5))
        return f"{r.choice(data.PLATE_PROVINCES)}{r.choice(data.PLATE_LETTERS)}{tail}"

    # --- records -------------------------------------------------------------

    _FIELDS = (
        "name", "gender", "phone", "id_card", "email", "address",
        "company", "bank_card", "uscc", "date", "datetime", "ipv4", "plate",
    )

    @classmethod
    def fields(cls) -> list[str]:
        """Return the sorted list of available field names."""
        return sorted(cls._FIELDS)

    def value(self, field: str):
        if field not in self._FIELDS:
            raise KeyError(f"unknown field {field!r}; available: {self.fields()}")
        return getattr(self, field)()

    def record(self, fields: list[str]) -> dict[str, str]:
        return {f: self.value(f) for f in fields}

    def records(self, n: int, fields: list[str]) -> list[dict[str, str]]:
        return [self.record(fields) for _ in range(n)]

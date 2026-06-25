"""Checksum algorithms for Chinese identifiers.

These are the published, standard algorithms — implemented here so generated data
is genuinely *valid*, not just correctly-shaped:

- Resident ID card (居民身份证): ISO 7064 MOD 11-2 check digit (GB 11643-1999).
- Bank card (银行卡): Luhn / ISO 7812 check digit.
- Unified Social Credit Code (统一社会信用代码): MOD 31-3 check char (GB 32100-2015).

Each algorithm has both a ``*_check_*`` (compute) and an ``*_is_valid`` (verify)
function, and is covered by tests against known vectors.
"""

from __future__ import annotations

# --- Resident ID card (GB 11643-1999, ISO 7064 MOD 11-2) ---------------------

_ID_WEIGHTS = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
_ID_CHECK_CODES = "10X98765432"


def idcard_check_digit(first17: str) -> str:
    """Return the 18th check character for the first 17 digits of an ID card."""
    if len(first17) != 17 or not first17.isdigit():
        raise ValueError("first17 must be exactly 17 digits")
    total = sum(int(d) * w for d, w in zip(first17, _ID_WEIGHTS))
    return _ID_CHECK_CODES[total % 11]


def idcard_is_valid(idcard: str) -> bool:
    """Validate an 18-character ID card by its check digit."""
    if len(idcard) != 18:
        return False
    first17, check = idcard[:17], idcard[17].upper()
    if not first17.isdigit():
        return False
    try:
        return idcard_check_digit(first17) == check
    except ValueError:
        return False


# --- Bank card (Luhn / ISO 7812) ---------------------------------------------


def _luhn_sum(digits: str) -> int:
    total = 0
    # Double every second digit counting from the right.
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total


def luhn_check_digit(number_without_check: str) -> str:
    """Return the Luhn check digit for a number missing its final digit."""
    if not number_without_check.isdigit():
        raise ValueError("number must contain only digits")
    # The check digit makes the total (incl. itself, in the units position) ≡ 0.
    total = _luhn_sum(number_without_check + "0")
    return str((10 - total % 10) % 10)


def luhn_is_valid(number: str) -> bool:
    """Validate a full number (including its check digit) by the Luhn algorithm."""
    if not number or not number.isdigit():
        return False
    return _luhn_sum(number) % 10 == 0


# --- Unified Social Credit Code (GB 32100-2015, MOD 31-3) ---------------------

_USCC_CHARSET = "0123456789ABCDEFGHJKLMNPQRTUWXY"  # 31 chars, excludes I O S V Z
_USCC_WEIGHTS = (1, 3, 9, 27, 19, 26, 16, 17, 20, 29, 25, 13, 8, 24, 10, 30, 28)
_USCC_INDEX = {ch: i for i, ch in enumerate(_USCC_CHARSET)}


def uscc_check_char(first17: str) -> str:
    """Return the 18th check character for the first 17 chars of a USCC."""
    if len(first17) != 17:
        raise ValueError("first17 must be exactly 17 characters")
    total = 0
    for ch, w in zip(first17, _USCC_WEIGHTS):
        if ch not in _USCC_INDEX:
            raise ValueError(f"illegal USCC character: {ch!r}")
        total += _USCC_INDEX[ch] * w
    check = 31 - (total % 31)
    if check == 31:
        check = 0
    return _USCC_CHARSET[check]


def uscc_is_valid(code: str) -> bool:
    """Validate an 18-character Unified Social Credit Code by its check char."""
    if len(code) != 18:
        return False
    try:
        return uscc_check_char(code[:17]) == code[17]
    except ValueError:
        return False

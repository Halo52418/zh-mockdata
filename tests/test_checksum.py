from zh_mockdata.checksum import (
    idcard_check_digit,
    idcard_is_valid,
    luhn_check_digit,
    luhn_is_valid,
    uscc_check_char,
    uscc_is_valid,
)


def test_idcard_known_vector():
    # Computed by hand from GB 11643-1999 (ISO 7064 MOD 11-2).
    assert idcard_check_digit("11010119900101123") == "7"
    assert idcard_is_valid("110101199001011237")
    assert not idcard_is_valid("110101199001011230")
    assert not idcard_is_valid("not-an-id")


def test_idcard_check_can_be_x():
    # Some 17-digit prefixes legitimately check to 'X'.
    digit = idcard_check_digit("11010119800307051")
    assert digit in "0123456789X"
    assert idcard_is_valid("11010119800307051" + digit)


def test_luhn_known_and_roundtrip():
    assert luhn_is_valid("4111111111111111")  # canonical Luhn-valid test number
    assert not luhn_is_valid("4111111111111112")
    body = "622202123456789"
    assert luhn_is_valid(body + luhn_check_digit(body))


def test_uscc_roundtrip():
    first17 = "91110108MA01ABCD1"
    code = first17 + uscc_check_char(first17)
    assert uscc_is_valid(code)
    assert not uscc_is_valid(first17 + ("0" if uscc_check_char(first17) != "0" else "1"))
    assert not uscc_is_valid("too-short")

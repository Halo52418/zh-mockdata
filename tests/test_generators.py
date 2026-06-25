import pytest

from zh_mockdata import MockData
from zh_mockdata.checksum import idcard_is_valid, luhn_is_valid, uscc_is_valid
from zh_mockdata.data import MOBILE_PREFIXES


def test_generated_identifiers_have_valid_checksums():
    m = MockData(seed=1)
    for _ in range(200):
        assert idcard_is_valid(m.id_card())
        assert luhn_is_valid(m.bank_card())
        assert uscc_is_valid(m.uscc())


def test_phone_shape():
    m = MockData(seed=2)
    for _ in range(50):
        phone = m.phone()
        assert len(phone) == 11 and phone.isdigit()
        assert phone[:3] in MOBILE_PREFIXES


def test_name_and_address_nonempty():
    m = MockData(seed=3)
    assert len(m.name()) >= 2
    assert "号" in m.address()


def test_fields_and_value():
    m = MockData(seed=4)
    assert "id_card" in MockData.fields()
    record = m.record(["name", "phone"])
    assert set(record) == {"name", "phone"}
    with pytest.raises(KeyError):
        m.value("not_a_field")

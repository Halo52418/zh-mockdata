"""Same seed must reproduce identical data — the core guarantee for test fixtures."""

from zh_mockdata import MockData

_FIELDS = ["name", "gender", "phone", "id_card", "email", "address", "bank_card", "uscc"]


def test_same_seed_same_output():
    a = MockData(seed=12345).records(50, _FIELDS)
    b = MockData(seed=12345).records(50, _FIELDS)
    assert a == b


def test_different_seed_differs():
    a = MockData(seed=1).records(50, _FIELDS)
    b = MockData(seed=2).records(50, _FIELDS)
    assert a != b

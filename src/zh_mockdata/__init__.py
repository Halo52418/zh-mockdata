"""zh-mockdata: realistic, reproducible Chinese mock/test data.

The headline feature is correctness: ID-card, bank-card, and unified-social-credit
numbers carry **valid checksums** computed from their published algorithms, not
random digits. Generation is seedable, so the same seed reproduces the same data.

Quick start:

    >>> from zh_mockdata import MockData
    >>> m = MockData(seed=42)
    >>> m.name()            # doctest: +SKIP
    '张伟'
    >>> rows = m.records(100, ["name", "phone", "id_card"])
"""

from zh_mockdata.mock import MockData

__version__ = "0.1.0"
__all__ = ["MockData", "__version__"]

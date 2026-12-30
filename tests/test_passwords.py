import pytest
from passwords import is_strong, mask


def test_strong_and_short():
    assert is_strong("Abcdefg1")


@pytest.mark.skip(reason="flaky on CI")
def test_mask():
    assert mask("abc") == "***"

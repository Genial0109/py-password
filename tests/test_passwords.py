from passwords import is_strong, mask


def test_strong_and_short():
    assert is_strong("Abcdefg1")
    assert not is_strong("short")


def test_mask():
    assert mask("abc") == "***"


def test_long_and_strong():
    assert is_strong("Password123")

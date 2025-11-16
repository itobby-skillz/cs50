from plates import is_valid


def test_starts_with_two_alphabets():
    assert is_valid("10AA") is False
    assert is_valid("ABCDEF") is True
    assert is_valid("XY1005") is True
    assert is_valid("AA") is True
    assert is_valid("A2") is False
    assert is_valid("2") is False
    assert is_valid("22") is False


def test_starts_with_zero_placement():
    assert is_valid("01") is False
    assert is_valid("012DEF") is False
    assert is_valid("XY0005") is False


def test_maximum_characters():
    assert is_valid("ABCDEFG") is False


def test_minimum_characters():
    assert is_valid("A") is False


def test_number_placements():
    assert is_valid("AAA2") is True
    assert is_valid("AA2A") is False


def test_punctuations():
    assert is_valid("AA 22") is False
    assert is_valid("AA..22") is False

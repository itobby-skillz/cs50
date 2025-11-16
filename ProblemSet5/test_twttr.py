from twttr import shorten


def test_vowels():
    assert shorten("twitter") == "twttr"
    assert shorten("folder") == "fldr"


def test_upper_lower_cases():
    assert shorten("FOlder") == "Fldr"


def test_punctuations():
    assert shorten("folder's.") == "fldr's."


def test_numbers():
    assert shorten("twit419") == "twt419"

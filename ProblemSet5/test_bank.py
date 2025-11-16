from bank import value


def test_hello_greeting():
    assert value("hello") == 0
    assert value("hello there") == 0
    assert value("HELLO THERE") == 0


def test_hey_greeting():
    assert value("hey") == 20
    assert value("howdy there") == 20


def test_anything_else():
    assert value("my dear friend, how are you?") == 100


def test_empty_greeting():
    assert value("") == 100


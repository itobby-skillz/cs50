from um import count


def test_count():
    assert count("hello, um, um, world") == 2
    assert count("hello, um, world") == 1
    assert count("um, hello, um, world") == 2
    assert count("yum") == 0
    assert count("um") == 1
    assert count("UM, he UM llo, um, world") == 3

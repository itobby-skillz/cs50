from numb3rs import validate


def test_valid_ips():
    assert validate("0.0.0.0") == True
    assert validate("1.2.3.4") == True
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.0") == True
    assert validate("255.255.255.255") == True


def test_invalid_ips():
    assert validate("275.3.6.28") == False
    assert validate("200.300.300.300") == False
    assert validate("a.3.6.28") == False
    assert validate("1.2.3.1000") == False
    assert validate("512.512.512.512") == False
    assert validate("vcat") == False

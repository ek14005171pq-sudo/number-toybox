from toybox.is_prime import is_prime


def test_small():
    assert is_prime(2)
    assert is_prime(3)
    assert not is_prime(4)


def test_not_prime_below_two():
    assert not is_prime(1)
    assert not is_prime(0)
    assert not is_prime(-7)


def test_larger():
    assert is_prime(97)
    assert not is_prime(91)  # 7 * 13

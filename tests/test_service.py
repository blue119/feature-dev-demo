from src.service import get_value


def test_get_value():
    assert get_value(3) == 9

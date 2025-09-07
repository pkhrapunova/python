import pytest
from lab2_1 import check_number

def test_not_divisible_by_3_or_5():
    assert check_number(7) is True
    assert check_number(1) is True

def test_divisible_by_3_or_5():
    assert check_number(3) is False
    assert check_number(5) is False
    assert check_number(15) is False

def test_invalid_input():
    with pytest.raises(ValueError):
        check_number(0)
    with pytest.raises(ValueError):
        check_number(-5)
    with pytest.raises(ValueError):
        check_number("abc")  

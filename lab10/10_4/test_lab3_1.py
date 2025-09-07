import pytest
from lab3_1 import shift_left3

@pytest.mark.parametrize("a, b, c, expected", [
    (1, 2, 3, (2, 3, 1)),
    (10, 20, 30, (20, 30, 10)),
    (0, 0, 0, (0, 0, 0)),
    (-1, -2, -3, (-2, -3, -1)),
    (1.1, 2.2, 3.3, (2.2, 3.3, 1.1)),
])
def test_shift_left3(a, b, c, expected):
    assert shift_left3(a, b, c) == expected

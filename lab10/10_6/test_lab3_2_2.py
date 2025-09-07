import pytest
from lab3_2_2 import SumRange

@pytest.mark.parametrize("A, B, expected", [
    (1, 5, 15),      
    (5, 5, 5),      
    (-3, 3, 0),      
    (10, 7, 0),     
    (-2, 2, 0),      
])
def test_sumrange(A, B, expected):
    assert SumRange(A, B) == expected

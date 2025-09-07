import pytest
from lab2_2 import geometric_sum

def test_geometric_sum_basic():
    assert geometric_sum(2, 3) == 1 + 2 + 4 + 8  
    assert geometric_sum(1, 4) == 5 

def test_geometric_sum_negative_a():
    result = geometric_sum(-2, 3)
    assert result == 1 - 2 + 4 - 8  

def test_geometric_sum_float_a():
    result = geometric_sum(0.5, 2)
    assert result == 1 + 0.5 + 0.25  

def test_invalid_n():
    with pytest.raises(ValueError):
        geometric_sum(2, 0)
    with pytest.raises(ValueError):
        geometric_sum(2, -3)
    with pytest.raises(ValueError):
        geometric_sum(2, 3.5)  

def test_invalid_a():
    with pytest.raises(ValueError):
        geometric_sum("abc", 3)

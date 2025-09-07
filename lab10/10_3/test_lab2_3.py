
import pytest
from lab2_3 import find_k

def test_find_k_basic():
    k, A_prev, A_curr = find_k(0.5)
    assert isinstance(k, int)
    assert isinstance(A_prev, float)
    assert isinstance(A_curr, float)
    assert abs(A_curr - A_prev) < 0.5

def test_find_k_small_epsilon():
    k, A_prev, A_curr = find_k(1e-5)
    assert abs(A_curr - A_prev) < 1e-5
    assert k > 0

def test_invalid_epsilon():
    with pytest.raises(ValueError):
        find_k(0)
    with pytest.raises(ValueError):
        find_k(-0.1)
    with pytest.raises(ValueError):
        find_k("abc")
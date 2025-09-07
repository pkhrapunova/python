import pytest
from lab3_2_1 import DegToRad

@pytest.mark.parametrize("degrees, expected", [
    (0, 0),
    (180, 3.14),
    (90, 1.57),
    (360, 6.28),
    (45, 0.785),
    (60, 1.047),
    (30, 0.523),
])
def test_deg_to_rad_valid(degrees, expected):
    result = DegToRad(degrees)
    assert abs(result - expected) < 0.001
    
def test_deg_to_rad_invalid():
    with pytest.raises(ValueError):
        DegToRad(-0.1)
    with pytest.raises(ValueError):
        DegToRad(360.1)
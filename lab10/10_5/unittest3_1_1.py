import unittest
from lab3_2_1 import DegToRad

class TestDegToRad(unittest.TestCase):
    def test_valid_angles(self):
        self.assertAlmostEqual(DegToRad(0), 0, places=4)
        self.assertAlmostEqual(DegToRad(90), 1.5700, places=4)
        self.assertAlmostEqual(DegToRad(180), 3.1400, places=4)
        self.assertAlmostEqual(DegToRad(360), 6.2800, places=4)

    def test_invalid_angles(self):
        with self.assertRaises(ValueError):
            DegToRad(-1)
        with self.assertRaises(ValueError):
            DegToRad(361)

    def test_precision(self):
        self.assertAlmostEqual(DegToRad(45), 0.785, places=3)

if __name__ == '__main__':
    unittest.main()
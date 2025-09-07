import unittest
from lab2_2 import geometric_sum

class TestGeometricSum(unittest.TestCase):

    def test_basic_cases(self):
        self.assertAlmostEqual(geometric_sum(2, 3), 15.0) 
        self.assertAlmostEqual(geometric_sum(1, 4), 5.0)  
        self.assertAlmostEqual(geometric_sum(0.5, 2), 1 + 0.5 + 0.25)  

    def test_float_precision(self):
        result = geometric_sum(1.1, 3)  
        self.assertAlmostEqual(result, 4.641, places=3)

    def test_negative_a(self):
        result = geometric_sum(-1, 2)  
        self.assertEqual(result, 1)

    def test_invalid_n(self):
        with self.assertRaises(ValueError):
            geometric_sum(2, -1)
        with self.assertRaises(ValueError):
            geometric_sum(2, 0)
        with self.assertRaises(ValueError):
            geometric_sum(2, 3.5)

    def test_invalid_a(self):
        with self.assertRaises(ValueError):
            geometric_sum("abc", 3)

if __name__ == '__main__':
    unittest.main()
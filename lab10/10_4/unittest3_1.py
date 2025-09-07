import unittest
from lab3_1 import shift_left3

class TestShiftLeft3(unittest.TestCase):

    def test_integers(self):
        self.assertEqual(shift_left3(1, 2, 3), (2, 3, 1))

    def test_strings(self):
        self.assertEqual(shift_left3("a", "b", "c"), ("b", "c", "a"))

    def test_mixed_types(self):
        self.assertEqual(shift_left3(10, "x", 3.14), ("x", 3.14, 10))

    def test_all_equal(self):
        self.assertEqual(shift_left3(5, 5, 5), (5, 5, 5))

if __name__ == '__main__':
    unittest.main()

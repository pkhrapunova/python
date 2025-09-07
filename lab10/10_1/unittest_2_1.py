import unittest
from lab2_1 import check_number

class TestCheckNumber(unittest.TestCase):

    def test_divisible_by_3(self):
        self.assertFalse(check_number(9)) 

    def test_divisible_by_5(self):
        self.assertFalse(check_number(10)) 

    def test_divisible_by_both(self):
        self.assertFalse(check_number(15))  

    def test_not_divisible(self):
        self.assertTrue(check_number(7))  
        self.assertTrue(check_number(1))

    def test_invalid_zero(self):
        with self.assertRaises(ValueError):
            check_number(0)

    def test_invalid_negative(self):
        with self.assertRaises(ValueError):
            check_number(-5)

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            check_number(3.5)
        with self.assertRaises(ValueError):
            check_number("10")

if __name__ == '__main__':
    unittest.main()
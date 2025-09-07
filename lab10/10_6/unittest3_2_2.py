import unittest
from lab3_2_2 import SumRange

class TestSumRange(unittest.TestCase):

    def test_valid_range(self):
        self.assertEqual(SumRange(1, 5), 15) 
        self.assertEqual(SumRange(3, 7), 25)  
        self.assertEqual(SumRange(10, 10), 10)  
        self.assertEqual(SumRange(0, 0), 0)  

    def test_reverse_range(self):
        self.assertEqual(SumRange(5, 3), 0)  
        self.assertEqual(SumRange(10, 5), 0)  

    def test_empty_range(self):
        self.assertEqual(SumRange(3, 2), 0)  

if __name__ == '__main__':
    unittest.main()

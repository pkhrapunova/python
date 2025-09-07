import unittest
from lab2_3 import find_k

class TestFindK(unittest.TestCase):

    def test_valid_result_small_epsilon(self):
        k, A_prev, A_curr = find_k(0.01)
        self.assertIsInstance(k, int)
        self.assertIsInstance(A_prev, float)
        self.assertIsInstance(A_curr, float)
        self.assertLess(abs(A_curr - A_prev), 0.01)
        self.assertGreaterEqual(k, 3)

    def test_valid_result_large_epsilon(self):
        k, A_prev, A_curr = find_k(0.5)
        self.assertLess(abs(A_curr - A_prev), 0.5)

    def test_precision(self):
        eps = 1e-5
        k, A_prev, A_curr = find_k(eps)
        self.assertLess(abs(A_curr - A_prev), eps)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            find_k(0)
        with self.assertRaises(ValueError):
            find_k(-0.1)
        with self.assertRaises(ValueError):
            find_k("epsilon")

if __name__ == '__main__':
    unittest.main()

import unittest
from calc_mul import calc

class TestCalc(unittest.TestCase):

    # Normal valid inputs
    def test_valid_cases(self):
        self.assertEqual(1, calc(1, 1))  # Minimum boundary
        self.assertEqual(200, calc(10, 20))  # Valid value
        self.assertEqual(998001, calc(999, 999))  # Maximum boundary

    # Invalid integer inputs (out of range)
    def test_out_of_range(self):
        self.assertEqual(-1, calc(0, 100))  # Just before minimum boundary
        self.assertEqual(-1, calc(1000, 5))  # Just after maximum boundary
        self.assertEqual(-1, calc(-5, 500))  # Negative number
        self.assertEqual(-1, calc(500, 1001))  # One value out of range

    # Invalid non-integer inputs
    def test_invalid_types(self):
        self.assertEqual(-1, calc(1.5, 2))  # Float
        self.assertEqual(-1, calc("10", 5))  # String number
        self.assertEqual(-1, calc(5, 'y'))  # String character
        self.assertEqual(-1, calc('a', 'b'))  # Both are strings
        self.assertEqual(-1, calc(None, 5))  # None as input
        self.assertEqual(-1, calc(10, None))  # None as second input
        self.assertEqual(-1, calc([], 5))  # List as input
        self.assertEqual(-1, calc({}, 10))  # Dictionary as input

    # Completely invalid inputs
    def test_both_invalid(self):
        self.assertEqual(-1, calc(-1, 'x'))  # One negative, one string
        self.assertEqual(-1, calc('x', None))  # String and None
        self.assertEqual(-1, calc(1000, 0.5))  # Out of range and float

if __name__ == "__main__":
    unittest.main()


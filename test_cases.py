#!/usr/bin/python3

import unittest

from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc(unittest.TestCase):
    
    # Original sample tests (4個)
    
    def test_sample1(self):
        """Sample test: normal case 3 * 7 = 21"""
        self.assertEqual(21, calc(3, 7))
    
    def test_sample2(self):
        """Sample test: A is 0 (out of range), should return -1"""
        self.assertEqual(-1, calc(0, 150))
    
    def test_sample3(self):
        """Sample test: both A and B are strings, should return -1"""
        self.assertEqual(-1, calc('a', 'b'))
    
    def test_sample4(self):
        """Sample test: A is a float, should return -1"""
        self.assertEqual(-1, calc(0.1, 999))
    

    # Boundary value tests (正常系の境界) (4個)
    
    def test_boundary_min_valid(self):
        """Min boundary: 1 * 1 = 1"""
        self.assertEqual(1, calc(1, 1))
    
    def test_boundary_max_valid(self):
        """Max boundary: 999 * 999 = 998001"""
        self.assertEqual(998001, calc(999, 999))
    
    def test_boundary_mixed_min_max(self):
        """Mixed boundary: 1 * 999 = 999"""
        self.assertEqual(999, calc(1, 999))
    
    def test_normal_middle_value(self):
        """Normal case: 10 * 20 = 200"""
        self.assertEqual(200, calc(10, 20))
    
    # Invalid range tests (範囲外：整数) (3個)
    
    def test_invalid_range_a_zero(self):
        """A is 0 (below min), should return -1"""
        self.assertEqual(-1, calc(0, 1))
    
    def test_invalid_range_a_too_large(self):
        """A is 1000 (above max), should return -1"""
        self.assertEqual(-1, calc(1000, 1))
    
    def test_invalid_range_b_negative(self):
        """B is negative, should return -1"""
        self.assertEqual(-1, calc(10, -5))
    
    # Float/decimal tests (整数以外：小数) (2個)

    def test_invalid_type_float_a(self):
        """A is float 0.5, should return -1"""
        self.assertEqual(-1, calc(0.5, 10))
    
    def test_invalid_type_float_appears_integer(self):
        """A is 1.0 (float type), should return -1"""
        self.assertEqual(-1, calc(1.0, 999))
    
    # String tests (整数以外：文字列) (2個)

    def test_invalid_type_numeric_string(self):
        """A is numeric string '10', should return -1"""
        self.assertEqual(-1, calc('10', 20))
    
    def test_invalid_type_decimal_string(self):
        """A is decimal string '10.5', should return -1"""
        self.assertEqual(-1, calc('10.5', 20))
    
    # Special type tests (特殊型) (1個)
    
    def test_invalid_type_none(self):
        """A is None, should return -1"""
        self.assertEqual(-1, calc(None, 10))


if __name__ == '__main__':
    unittest.main()
#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc(unittest.TestCase):

    # --- 境界値分析（a に対するテスト） ---
    def test_a_lower_minus(self):
        self.assertEqual(-1, calc(0, 50))

    def test_a_lower(self):
        self.assertEqual(50, calc(1, 50))

    def test_a_lower_plus(self):
        self.assertEqual(100, calc(2, 50))

    def test_a_upper_minus(self):
        self.assertEqual(49900, calc(998, 50))

    def test_a_upper(self):
        self.assertEqual(49950, calc(999, 50))

    def test_a_upper_plus(self):
        self.assertEqual(-1, calc(1000, 50))

    def test_invalid_a_float(self):
        self.assertEqual(-1, calc(0.1, 50))

    def test_invalid_a_string(self):
        self.assertEqual(-1, calc('abc', 50))

    # --- 境界値分析（b に対するテスト） ---
    def test_b_lower_minus(self):
        self.assertEqual(-1, calc(50, 0))

    def test_b_lower(self):
        self.assertEqual(50, calc(50, 1))

    def test_b_lower_plus(self):
        self.assertEqual(100, calc(50, 2))

    def test_b_upper_minus(self):
        self.assertEqual(49900, calc(50, 998))

    def test_b_upper(self):
        self.assertEqual(49950, calc(50, 999))

    def test_b_upper_plus(self):
        self.assertEqual(-1, calc(50, 1000))

    def test_invalid_b_float(self):
        self.assertEqual(-1, calc(50, 0.1))

    def test_invalid_b_string(self):
        self.assertEqual(-1, calc(50, 'abc'))



#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):
    def test_valid_basic(self):
        self.assertEqual(1000, calc(2, 500))

    def test_boundary_min_a(self):
        self.assertEqual(100, calc(1, 100)) # A=1 OK

    def test_boundary_zero_a(self):
        self.assertEqual(-1, calc(0, 100))  # A=0 NG

    def test_boundary_max_b(self):
        self.assertEqual(9990, calc(10, 999)) # B=999 OK

    def test_boundary_1000_b(self):
        self.assertEqual(-1, calc(10, 1000)) # B=1000 NG

    def test_boundary_equal(self):
        self.assertEqual(-1, calc(10, 10))  # A=B NG

    def test_boundary_swap(self):
        self.assertEqual(-1, calc(20, 10))  # A>B NG

    def test_invalid_char_mixed(self):
        self.assertEqual(-1, calc('x', 100))

    def test_invalid_float(self):
        self.assertEqual(-1, calc(1.5, 100))
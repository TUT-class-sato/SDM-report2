#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test_boundary_min(self):
            self.assertEqual(1, calc(1, 1))

        def test_boundary_max(self):
            self.assertEqual(998001, calc(999, 999))

        def test_out_of_range_low(self):
            self.assertEqual(-1, calc(0, 10))

        def test_out_of_range_high(self):
            self.assertEqual(-1, calc(10, 1000))

        def test_decimal_input(self):
            self.assertEqual(-1, calc(0.1, 999))

        def test_string_input(self):
            self.assertEqual(-1, calc("a", 10))


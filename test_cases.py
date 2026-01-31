#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test_sample1 (self):
                self.assertEqual (21, calc(3,7))

        def test_sample2 (self):
                self.assertEqual (-1, calc(0,150))

        def test_sample3 (self):
                self.assertEqual (-1, calc('a','b'))

        def test_sample4 (self):
                self.assertEqual (-1, calc(0.1,999))

        def test_valid(self):
                self.assertEqual(250000, calc(500, 500))

        def test_boundary_a_min(self):
                self.assertEqual(500, calc(1, 500))

        def test_boundary_a_max(self):
                self.assertEqual(499500, calc(999, 500))

        def test_boundary_b_min(self):
                self.assertEqual(500, calc(500, 1))

        def test_boundary_b_max(self):
                self.assertEqual(499500, calc(500, 999))

        def test_out_of_range_a_min(self):
                self.assertEqual(-1, calc(0, 500))

        def test_out_of_range_a_max(self):
                self.assertEqual(-1, calc(1000, 500))

        def test_out_of_range_b_min(self):
                self.assertEqual(-1, calc(500, 0))

        def test_out_of_range_b_max(self):
                self.assertEqual(-1, calc(500, 1000))

        def test_float_a(self):
                self.assertEqual(-1, calc(1.5, 500))

        def test_string_a(self):
                self.assertEqual(-1, calc('abc', 500))

        def test_float_b(self):
                self.assertEqual(-1, calc(500, 1.5))

        def test_string_b(self):
                self.assertEqual(-1, calc(500, 'abc'))

        def test_invalid_both_out_of_range(self):
                self.assertEqual(-1, calc(0, 1000))

        def test_invalid_both_non_numeric(self):
                self.assertEqual(-1, calc('a', None))

        def test_boundary_float_a(self):
                self.assertEqual(-1, calc(1.0, 500))

        def test_boundary_float_b(self):
                self.assertEqual(-1, calc(500, 999.0))

        def test_bool_a(self):
                self.assertEqual(-1, calc(True, 500))
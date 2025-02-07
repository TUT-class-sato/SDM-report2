#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        # Equivalence Partitioning
        def test_sample1_valid_input(self):
                self.assertEqual(21, calc(3, 7))
        def test_sample2_invalid_range_1(self):
                self.assertEqual(-1, calc(1000, 50))
        def test_sample2_invalid_range_2(self):
                self.assertEqual(-1, calc(50, 1000))

        # Negative Testing
        def test_sample3_non_integer_input_1(self):
                self.assertEqual(-1, calc(0.1, 999))
        def test_sample3_non_integer_input_2(self):
                self.assertEqual(-1, calc(0.1, 100))
        def test_sample3_non_integer_input_3(self):
                self.assertEqual(-1, calc(999, 0.1))
        def test_sample3_non_integer_input_4(self):
                self.assertEqual(-1, calc(100, 0.1))
        def test_sample3_non_integer_input_5(self):
                self.assertEqual(-1, calc(3, 7.2))
        def test_sample3_non_integer_input_6(self):
                self.assertEqual(-1, calc(3.5, 7))
        def test_sample3_non_integer_input_7(self):
                self.assertEqual(-1, calc(3.5, 7.2))
        def test_sample3_non_integer_input_8(self):
                self.assertEqual(-1, calc('a', 'b'))

        # Boundary Value Analysis
        def test_sample4_boundary_values_1(self):
                self.assertEqual(-1, calc(0, 999))
        def test_sample4_boundary_values_2(self):
                self.assertEqual(999, calc(1, 999))
        def test_sample4_boundary_values_3(self):
                self.assertEqual(-1, calc(1000, 999))
        def test_sample4_boundary_values_4(self):
                self.assertEqual(998001, calc(999, 999))
        def test_sample4_boundary_values_5(self):
                self.assertEqual(-1, calc(999, 0))
        def test_sample4_boundary_values_6(self):
                self.assertEqual(999, calc(999, 1))
        def test_sample4_boundary_values_7(self):
                self.assertEqual(-1, calc(999, 1000))
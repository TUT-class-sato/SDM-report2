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

        def test_valid_min(self):
                self.assertEqual(1, calc(1, 1))

        def test_valid_mid(self):
                self.assertEqual(200, calc(10, 20))

        def test_valid_max(self):
                self.assertEqual(998001, calc(999, 999))

        def test_invalid_zeroA(self):
                self.assertEqual(-1, calc(0, 10))

        def test_invalid_zeroB(self):
                self.assertEqual(-1, calc(5, 0))

        def test_invalid_overA(self):
                self.assertEqual(-1, calc(1000, 5))

        def test_invalid_overB(self):
                self.assertEqual(-1, calc(5, 2000))

        def test_invalid_string(self):
                self.assertEqual(-1, calc("abc", 10))

        def test_invalid_floatA(self):
                self.assertEqual(-1, calc(1.5, 20))

        def test_invalid_floatB(self):
                self.assertEqual(-1, calc(20, 1.5))

        def test_invalid_both_strings(self):
                 self.assertEqual(-1, calc("10", "20"))

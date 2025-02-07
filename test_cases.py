#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test_case1_1 (self):
                self.assertEqual (999, calc(1,999))
        def test_case1_2 (self):
                self.assertEqual (999, calc(999,1))
        def test_case1_3 (self):
                self.assertEqual (-1, calc(0,999))
        def test_case1_4 (self):
                self.assertEqual (-1, calc(999,0))
        def test_case1_5 (self):
                self.assertEqual (-1, calc(1,1000))
        def test_case1_6 (self):
                self.assertEqual (-1, calc(1000,1))
        def test_case1_7 (self):
                self.assertEqual (-1, calc(0,1000))
        def test_case1_8 (self):
                self.assertEqual (-1, calc(1000,0))

        def test_case2_1 (self):
                self.assertEqual (-1, calc(1.1,989.9))
        def test_case2_2 (self):
                self.assertEqual (-1, calc(989.9,1.1))
        def test_case2_3 (self):
                self.assertEqual (-1, calc(0.9,989.9))
        def test_case2_4 (self):
                self.assertEqual (-1, calc(989.9,0.9))
        def test_case2_5 (self):
                self.assertEqual (-1, calc(1.1,999.1))
        def test_case2_6 (self):
                self.assertEqual (-1, calc(999.1,1.1))
        def test_case2_7 (self):
                self.assertEqual (-1, calc(0.9,999.1))
        def test_case2_8 (self):
                self.assertEqual (-1, calc(999.1,0.9))

        def test_case3_1 (self):
                self.assertEqual (-1, calc("one",999))
        def test_case3_2 (self):
                self.assertEqual (-1, calc(1,"two"))
        def test_case3_3 (self):
                self.assertEqual (-1, calc("one","two"))

        def test_case4_1 (self):
                self.assertEqual (-1, calc("10yen",10))
        def test_case4_2 (self):
                self.assertEqual (-1, calc(10,"10yen"))
        def test_case4_3 (self):
                self.assertEqual (-1, calc("10m","10m"))


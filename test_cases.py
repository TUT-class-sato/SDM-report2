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

        def test01 (self):
                self.assertEqual (1, calc(1,1.0))

        def test02 (self):
                self.assertEqual (999, calc(999.0,"1"))

        def test03 (self):
                self.assertEqual (999, calc("1.0",999))

        def test04 (self):
                self.assertEqual (998001, calc("999","999.0"))

        def test05 (self):
                self.assertEqual (-1, calc(0,1))

        def test06 (self):
                self.assertEqual (-1, calc(999,1000))

        def test07 (self):
                self.assertEqual (-1, calc("999",0.0))

        def test08 (self):
                self.assertEqual (-1, calc(1000.0,"1"))

        def test09 (self):
                self.assertEqual (-1, calc(1.0,"0"))

        def test10 (self):
                self.assertEqual (-1, calc("1000",999.0))

        def test11 (self):
                self.assertEqual (-1, calc("0.0","999.0"))

        def test12 (self):
                self.assertEqual (-1, calc("1.0","1000.0"))

        def test13 (self):
                self.assertEqual (-1, calc("1",1.1))

        def test14 (self):
                self.assertEqual (-1, calc(998.9,1.0))

        def test15 (self):
                self.assertEqual (-1, calc("1.1","999.0"))

        def test16 (self):
                self.assertEqual (-1, calc(999,"998.9"))

        def test17 (self):
                self.assertEqual (-1, calc(None,"1.0"))

        def test18 (self):
                self.assertEqual (-1, calc(999.0,""))

        def test19 (self):
                self.assertEqual (-1, calc("ab100cd",1))
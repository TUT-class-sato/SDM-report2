#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test1 (self):
                self.assertEqual (1, calc(1,1))

        def test2 (self):
                self.assertEqual (998001, calc(999,999))

        def test3 (self):
                self.assertEqual (-1, calc(0,10))

        def test4 (self):
                self.assertEqual (-1, calc(1000,10))

        def test5 (self):
                self.assertEqual (-1, calc(0.1,999))

        def test6 (self):
                self.assertEqual (-1, calc("a",10))

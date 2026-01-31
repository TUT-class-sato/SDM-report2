#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test_sample1 (self):
                self.assertEqual (1, calc(1,1))

        def test_sample2 (self):
                self.assertEqual (999, calc(1,999))

        def test_sample3 (self):
                self.assertEqual (998001, calc(999,999))

        def test_sample4 (self):
                self.assertEqual (250000, calc(500,500))
        
        def test_sample5 (self):
                self.assertEqual (-1, calc(0,100))
        
        def test_sample6 (self):
                self.assertEqual (-1, calc(1000,100))

        def test_sample7 (self):
                self.assertEqual (-1, calc(1.5,200))

        def test_sample8 (self):
                self.assertEqual (-1, calc(-1,300))

        def test_sample9 (self):
                self.assertEqual (-1, calc('123',400))
        
        def test_sample10 (self):
                self.assertEqual (-1, calc("abc",500))
        
        def test_sample11 (self):
                self.assertEqual (-1, calc('',600))
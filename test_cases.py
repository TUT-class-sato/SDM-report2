#!/usr/bin/python3
import unittest
from calc_mul import calc

class TestCalc (unittest.TestCase):
        def test_sample1 (self):
                self.assertEqual (21, calc(3,7))
        def test_boundary_min_1 (self):
                self.assertEqual (1, calc(1,1))
        def test_boundary_max_1 (self):
                self.assertEqual (998001, calc(999,999))
        def test_boundary_mix_1 (self):
                self.assertEqual (999, calc(1,999))
        def test_ab_order_1 (self):
                self.assertEqual (21, calc(7,3))
        def test_sample2 (self):
                self.assertEqual (-1, calc(0,150))
        def test_boundary_invalid_min (self):
                self.assertEqual (-1, calc(1,0))
        def test_boundary_invalid_max (self):
                self.assertEqual (-1, calc(999,1000))
        def test_sample3 (self):
                self.assertEqual (-1, calc('a','b'))
        def test_sample4 (self):
                self.assertEqual (-1, calc(0.1,999))
        def test_float_string (self):
                self.assertEqual (-1, calc("0.1","999"))

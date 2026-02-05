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
        
        # 境界値：有効な最小値
        def test_boundary_min (self):
                self.assertEqual (1, calc(1,1))

        # 境界値：有効な最大値
        def test_boundary_max (self):
                self.assertEqual (998001, calc(999,999))

        # 境界値：範囲外（上限）
        def test_out_of_range (self):
                 self.assertEqual (-1, calc(1,1000))

        # 境界値：範囲外（下限）
        def test_out_of_range1 (self):
                 self.assertEqual (-1, calc(1,0))

        # 境界値：A>Bのとき）
        def test_order_independence (self):
                 self.assertEqual (21, calc(7,3))





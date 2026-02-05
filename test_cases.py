#!/usr/bin/python3

import unittest
from calc_mul import calc

class TestCalc (unittest.TestCase):

        # --- 有効な入力 (1 <= n <= 999) ---
        def test_sample1 (self):
                self.assertEqual (21, calc(3,7))

        # 境界値: 最小値 (1)
        def test_boundary_min_1 (self):
                self.assertEqual (1, calc(1,1))

        # 境界値: 最大値 (999)
        def test_boundary_max_1 (self):
                self.assertEqual (998001, calc(999,999))
        
        # 境界値: 混在
        def test_boundary_mix_1 (self):
                self.assertEqual (999, calc(1,999))
        
        # A > B のケース (仕様ではAとBの大小関係に制限はないはず)
        def test_ab_order_1 (self):
                self.assertEqual (21, calc(7,3))


        # --- 無効な入力 (範囲外) ---
        def test_sample2 (self):
                self.assertEqual (-1, calc(0,150))

        # 境界値: 0 (下限の一つ外)
        def test_boundary_invalid_min (self):
                self.assertEqual (-1, calc(1,0))

        # 境界値: 1000 (上限の一つ外)
        def test_boundary_invalid_max (self):
                self.assertEqual (-1, calc(999,1000))


        # --- 無効な入力 (型違い) ---
        def test_sample3 (self):
                self.assertEqual (-1, calc('a','b'))

        def test_sample4 (self):
                self.assertEqual (-1, calc(0.1,999))

        def test_float_string (self):
                self.assertEqual (-1, calc("0.1","999"))

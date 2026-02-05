#!/usr/bin/python3
# test_cases_2.py

import unittest
from calc_mul import calc

class TestCalc (unittest.TestCase):

    # --- 有効な境界値テスト (1から999) ---
    def test_valid_min_min(self):
        # 最小値 x 最小値
        self.assertEqual (1, calc(1,1))

    def test_valid_max_max(self):
        # 最大値 x 最大値
        self.assertEqual (998001, calc(999,999))

    def test_valid_min_max(self):
        # 最小値 x 最大値
        self.assertEqual (999, calc(1,999))

    def test_valid_max_min(self):
        # 最大値 x 最小値 (順序逆転)
        self.assertEqual (999, calc(999,1))

    # --- 文字列入力の許容テスト ---
    def test_valid_string_input(self):
        # 文字列としての入力も仕様上許容される
        self.assertEqual (200, calc("10", "20"))

    # --- 無効な境界値テスト (0, 1000) ---
    def test_invalid_low_a(self):
        self.assertEqual (-1, calc(0, 100))

    def test_invalid_high_a(self):
        self.assertEqual (-1, calc(1000, 100))

    def test_invalid_low_b(self):
        self.assertEqual (-1, calc(100, 0))

    def test_invalid_high_b(self):
        self.assertEqual (-1, calc(100, 1000))

    # --- 型・フォーマットのテスト ---
    def test_invalid_float(self):
        # 小数は不許可
        self.assertEqual (-1, calc(0.1, 999))

    def test_invalid_string(self):
        # 数値でない文字列は不許可
        self.assertEqual (-1, calc("xyz", 100))
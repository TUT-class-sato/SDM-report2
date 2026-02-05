#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):
        
        """True"""
        def test_valid_string_input(self):
            """同値分割: 文字列としての数字入力"""
            self.assertEqual(200, calc("10", "20"))
            self.assertEqual(998001, calc("999", "999"))

        def test_valid_basic(self):
            """同値分割: 有効な整数"""
            self.assertEqual(21, calc(3, 7))
            self.assertEqual(1200, calc(30, 40))

        def test_valid_min_boundary(self):
            """境界値分析: 最小値を含むケース"""
            self.assertEqual(1, calc(1, 1))
            self.assertEqual(50, calc(1, 50))
            self.assertEqual(50, calc(50, 1))

        def test_valid_max_boundary(self):
            """境界値分析: 最大値を含むケース"""
            self.assertEqual(998001, calc(999, 999))
            self.assertEqual(9990, calc(10, 999))
            self.assertEqual(9990, calc(999, 10))

        def test_valid_mixed_boundary(self):
            """境界値分析: 最小値と最大値の組み合わせ"""
            self.assertEqual(999, calc(1, 999))
            self.assertEqual(999, calc(999, 1))

        """False"""
        def test_invalid_boundary_zero(self):
            """境界値分析: 最小値の直下 (0)"""
            self.assertEqual(-1, calc(0, 100))
            self.assertEqual(-1, calc(100, 0))
            self.assertEqual(-1, calc(0, 0))

        def test_invalid_boundary_thousand(self):
            """境界値分析: 最大値の直上 (1000)"""
            self.assertEqual(-1, calc(1000, 50))
            self.assertEqual(-1, calc(50, 1000))
            self.assertEqual(-1, calc(1000, 1000))

        def test_invalid_negative(self):
            """同値分割: 負の数"""
            self.assertEqual(-1, calc(-1, 50))
            self.assertEqual(-1, calc(50, -100))

        def test_invalid_float(self):
            """同値分割: 小数 (浮動小数点数)"""
            self.assertEqual(-1, calc(0.1, 999))
            self.assertEqual(-1, calc(10, 1.5))
            self.assertEqual(-1, calc(1.0, 50))

        def test_invalid_string_alpha(self):
            """同値分割: 英字文字列"""
            self.assertEqual(-1, calc("abc", 10))
            self.assertEqual(-1, calc(10, "abc"))

        def test_invalid_string_mixed(self):
            """同値分割: 数字と文字の混在"""
            self.assertEqual(-1, calc("10a", 10))
            self.assertEqual(-1, calc(10, "a10"))

        def test_invalid_empty_none(self):
            """同値分割: 空文字やNone"""
            self.assertEqual(-1, calc("", 10))
            self.assertEqual(-1, calc(10, ""))
            self.assertEqual(-1, calc(None, 10))
            self.assertEqual(-1, calc(10, None))

        def test_invalid_whitespace_leading(self):
            """同値分割: 先頭の空白"""
            self.assertEqual(-1, calc(" 10", 50))
            self.assertEqual(-1, calc(50, " 10"))

        def test_invalid_whitespace_trailing(self):
            """同値分割: 末尾の空白"""
            self.assertEqual(-1, calc("50 ", 10))
            self.assertEqual(-1, calc(10, "50 "))

        def test_invalid_whitespace_middle(self):
            """同値分割: 途中の空白"""
            self.assertEqual(-1, calc("1 0", 50))
            self.assertEqual(-1, calc(50, "1 0"))
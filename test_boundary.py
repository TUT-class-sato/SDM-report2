#!/usr/bin/python3

import unittest
from calc_mul import calc

class TestBoundary(unittest.TestCase):

    # 同値分割法

    def test_valid_middle(self):
        """有効同値クラス (正常系)"""
        self.assertEqual(250000, calc(500, 500))

    def test_invalid_under(self):
        """無効同値クラス(範囲外) (異常系)"""
        self.assertEqual(-1, calc(-10, 500))

    def test_invalid_type_float(self):
        """無効同値クラス(型違い) (異常系) - 浮動小数点数"""
        self.assertEqual(-1, calc(1.5, 500))

    def test_invalid_type_string(self):
        """無効同値クラス(型違い)の代表値 (異常系) - 文字列"""
        self.assertEqual(-1, calc("abc", 500))

    # 境界値分析

    def test_boundary_lower_valid(self):
        """下限境界値 (正常系)"""
        self.assertEqual(1, calc(1, 1))
        self.assertEqual(999, calc(1, 999))
        self.assertEqual(999, calc(999, 1))

    def test_boundary_lower_invalid(self):
        """下限境界値のすぐ外側 (異常系)"""
        self.assertEqual(-1, calc(0, 500))
        self.assertEqual(-1, calc(500, 0))
        self.assertEqual(-1, calc(0, 0))

    def test_boundary_upper_valid(self):
        """上限境界値 (正常系)"""
        self.assertEqual(999*999, calc(999, 999))

    def test_boundary_upper_invalid(self):
        """上限境界値のすぐ外側 (異常系)"""
        self.assertEqual(-1, calc(1000, 500))
        self.assertEqual(-1, calc(500, 1000))
        self.assertEqual(-1, calc(1000, 1000))

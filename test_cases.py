#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):
    
    # 正常系テスト

    # 正の整数同士
    def test_normal1(self):
        self.assertEqual(21, calc(3,7))

    def test_normal2(self):
        self.assertEqual(5, calc(1,5))

    # 大きな値
    def test_large(self):
        self.assertEqual(998001, calc(999,999))


    # 境界値テスト

    # 最小の正の整数
    def test_boundary_min(self):
        self.assertEqual(1, calc(1,1))

    # 0を含む（境界外）
    def test_zero1(self):
        self.assertEqual(-1, calc(0,5))

    def test_zero2(self):
        self.assertEqual(-1, calc(5,0))

    # 負数（境界外）
    def test_negative1(self):
        self.assertEqual(-1, calc(-1,5))

    def test_negative2(self):
        self.assertEqual(-1, calc(5,-1))


    # 型の異常系

    # 小数
    def test_float1(self):
        self.assertEqual(-1, calc(0.1,5))

    def test_float2(self):
        self.assertEqual(-1, calc(3,2.5))

    # 文字列
    def test_string1(self):
        self.assertEqual(-1, calc("a","b"))

    def test_string2(self):
        self.assertEqual(-1, calc("3",5))

    # None
    def test_none(self):
        self.assertEqual(-1, calc(None,5))

    # bool
    def test_bool(self):
        self.assertEqual(-1, calc(True,5))
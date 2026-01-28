#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

    # 有効入力（有効同値クラス）
    def test1(self):
        self.assertEqual(200, calc(10, 20))

    def test2(self):
        self.assertEqual(200, calc(20, 10))

    # 境界値（境界値分割法）
    def test3(self):
        self.assertEqual(1, calc(1, 1))

    def test4(self):
        self.assertEqual(998001, calc(999, 999))

    # 範囲外（境界外）
    def test5(self):
        self.assertEqual(-1, calc(0, 10))

    def test6(self):
        self.assertEqual(-1, calc(1000, 10))

    # 小数入力（無効同値クラス）
    def test7(self):
        self.assertEqual(-1, calc(0.1, 999))

    # 型不正入力（無効同値クラス）
    def test8(self):
        self.assertEqual(-1, calc("a", 10))

    def test9(self):
        self.assertEqual(-1, calc("a", "b"))

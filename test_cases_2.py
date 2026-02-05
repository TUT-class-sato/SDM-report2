#!/usr/bin/python3

import unittest
from calc_mul import calc


class TestCalc(unittest.TestCase):

    # 正常系（同値分割）：1〜999 の整数
    def test_valid_normal(self):
        self.assertEqual(21, calc(3, 7))

    # 境界値（下限）：1 を含む場合
    def test_boundary_min(self):
        self.assertEqual(999, calc(1, 999))

    # 境界値（上限）：999 を含む場合
    def test_boundary_max(self):
        self.assertEqual(998001, calc(999, 999))

    # 異常系：下限未満（0）
    def test_invalid_zero(self):
        self.assertEqual(-1, calc(0, 150))

    # 異常系：整数以外（文字列）
    def test_invalid_string(self):
        self.assertEqual(-1, calc('a', 'b'))

    # 異常系：整数以外（浮動小数点数）
    def test_invalid_float(self):
        self.assertEqual(-1, calc(0.1, 999))


if __name__ == '__main__':
    unittest.main()

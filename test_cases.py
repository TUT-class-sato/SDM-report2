#!/usr/bin/python3

import unittest
from calc_mul import calc

class TestCalc (unittest.TestCase):

    # 既存のテスト
    def test_sample1 (self):
        self.assertEqual (21, calc(3,7))

    def test_sample2 (self):
        self.assertEqual (-1, calc(0,150))

    def test_sample3 (self):
        self.assertEqual (-1, calc('a','b'))

    def test_sample4 (self):
        self.assertEqual (-1, calc(0.1,999))

    # 境界値テスト - 最小値
    def test_boundary_min_valid(self):
        """最小の有効値: 1×1"""
        self.assertEqual(1, calc(1, 1))
    
    def test_boundary_min_A(self):
        """Aの最小境界値"""
        self.assertEqual(999, calc(1, 999))
    
    def test_boundary_min_B(self):
        """Bの最小境界値"""
        self.assertEqual(999, calc(999, 1))
    
    # 境界値テスト - 最大値
    def test_boundary_max_valid(self):
        """最大の有効値: 999×999"""
        self.assertEqual(998001, calc(999, 999))
    
    def test_boundary_max_A_invalid(self):
        """Aが最大値を超過: 1000"""
        self.assertEqual(-1, calc(1000, 1))
    
    def test_boundary_max_B_invalid(self):
        """Bが最大値を超過: 1000"""
        self.assertEqual(-1, calc(1, 1000))
    
    # 境界値テスト - 最小値未満
    def test_boundary_zero_A(self):
        """Aが0（既存のtest_sample2と重複だが明示的に）"""
        self.assertEqual(-1, calc(0, 1))
    
    def test_boundary_zero_B(self):
        """Bが0"""
        self.assertEqual(-1, calc(1, 0))
    
    def test_boundary_negative_A(self):
        """Aが負の値"""
        self.assertEqual(-1, calc(-1, 1))
    
    def test_boundary_negative_B(self):
        """Bが負の値"""
        self.assertEqual(-1, calc(1, -1))
    
    # 順序のテスト（A>Bのケース）
    def test_order_A_greater_than_B(self):
        """A>Bの場合も有効であるべき"""
        self.assertEqual(21, calc(7, 3))
    
    def test_order_large_A_small_B(self):
        """大きいAと小さいB"""
        self.assertEqual(999, calc(999, 1))
    
    # 中間値テスト
    def test_valid_medium_values(self):
        """中間値での計算"""
        self.assertEqual(5000, calc(50, 100))
    
    # 型エラーテスト
    def test_float_A(self):
        """Aが浮動小数点数"""
        self.assertEqual(-1, calc(1.5, 10))
    
    def test_float_B(self):
        """Bが浮動小数点数"""
        self.assertEqual(-1, calc(10, 1.5))
    
    def test_float_both(self):
        """両方が浮動小数点数"""
        self.assertEqual(-1, calc(1.5, 2.5))
    
    def test_string_A(self):
        """Aが文字列"""
        self.assertEqual(-1, calc('abc', 1))
    
    def test_string_B(self):
        """Bが文字列"""
        self.assertEqual(-1, calc(1, 'xyz'))
    
    def test_none_A(self):
        """AがNone"""
        self.assertEqual(-1, calc(None, 1))
    
    def test_none_B(self):
        """BがNone"""
        self.assertEqual(-1, calc(1, None))
    
    # エッジケース
    def test_both_boundaries(self):
        """両方とも境界値付近"""
        self.assertEqual(4, calc(2, 2))

if __name__ == '__main__':
    unittest.main()
#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        # 有効同値の代表値
        def test_valid (self):
                self.assertEqual (10000, calc(100,100))

        #bのテスト
        def test_in_low_border_b (self):
                self.assertEqual (100, calc(100,1))

        def test_in_up_border_b (self):
                self.assertEqual (99900, calc(100,999))
        
        def test_out_low_border_b (self):
                self.assertEqual (-1, calc(100,0))

        def test_out_up_border_b (self):
                self.assertEqual (-1, calc(100,1000))

        def test_decimal_b (self):
                self.assertEqual (-1, calc(100,1.1))
        
        def test_float_b (self):
                self.assertEqual (-1, calc(100,999.0))

        def test_negative_b (self):
                self.assertEqual (-1, calc(100,-100))

        def test_string_b (self):
                self.assertEqual (-1, calc(100,'hoge'))

        def test_none_b (self):
                self.assertEqual (-1, calc(100,None))
        
        def test_overflow_b (self):
                self.assertEqual (-1, calc(100,2147483647))
        def test_underflow_b (self):
                self.assertEqual (-1, calc(100,-2147483647))
        
        
        #aのテスト
        def test_in_low_border_a (self):
                self.assertEqual (100, calc(1,100))

        def test_in_up_border_a (self):
                self.assertEqual (99900, calc(999,100))
        
        def test_out_low_border_a (self):
                self.assertEqual (-1, calc(0,100))

        def test_out_up_border_a (self):
                self.assertEqual (-1, calc(1000,100))

        def test_decimal_a (self):
                self.assertEqual (-1, calc(1.1,100))
        
        
        def test_float_a (self):
                self.assertEqual (-1, calc(999.0,100))
        
        def test_negative_a (self):
                self.assertEqual (-1, calc(-100,100))

        def test_string_a (self):
                self.assertEqual (-1, calc('hoge',100))

        def test_none_a (self):
                self.assertEqual (-1, calc(None,100))
        
        def test_overflow_a (self):
                self.assertEqual (-1, calc(2147483647,100))

        def test_underflow_a (self):
                self.assertEqual (-1, calc(-2147483647,100))

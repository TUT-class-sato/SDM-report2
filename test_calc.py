
import unittest
from calc_mul import calc

class TestCalc (unittest.TestCase):
    def test_sample1_self (self):
                self.assertEqual (1, calc(1,1))
    def test_sample2_self (self):
                self.assertEqual (998001, calc(999,999))
    def test_sample3_self (self):
                self.assertEqual (-1, calc(0,500))
    def test_sample4_self (self):
                self.assertEqual (-1, calc(0.1,1))
    def test_sample5_self (self):
                self.assertEqual (-1, calc(1000,500))
    def test_sample6_self (self):
                self.assertEqual (-1, calc("a",10))


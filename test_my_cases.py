#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):
        #同値分割法
        #有効同値
        def test_sample01 (self):
                self.assertEqual (21, calc(3,7))

        def test_sample02 (self):
                self.assertEqual (21, calc(7,3))
        #無効同値
        def test_sample03 (self):
                self.assertEqual (-1, calc(-1,7))

        def test_sample04 (self):
                self.assertEqual (-1, calc(3,-1))
        
        def test_sample05 (self):
                self.assertEqual (-1, calc(1000,7))

        def test_sample06 (self):
                self.assertEqual (-1, calc(3,1000))

        def test_sample07 (self):
                self.assertEqual (-1, calc(0.1,7))

        def test_sample08 (self):
                self.assertEqual (-1, calc(3,99.9))
        
        def test_sample09 (self):
                self.assertEqual (-1, calc('a',7))

        def test_sample10 (self):
                self.assertEqual (-1, calc(3,'b'))
        
        def test_sample11 (self):
                self.assertEqual (-1, calc('3',7))

        def test_sample12 (self):
                self.assertEqual (-1, calc(3,'7'))
        #境界値分析
        def test_sample13 (self):
                self.assertEqual (-1, calc(0,7))

        def test_sample14 (self):
                self.assertEqual (7, calc(1,7))
                
        def test_sample15 (self):
                self.assertEqual (-1, calc(3,0))

        def test_sample16 (self):
                self.assertEqual (3, calc(3,1))
        
        def test_sample17 (self):
                self.assertEqual (6993, calc(999,7))

        def test_sample18 (self):
                self.assertEqual (-1, calc(1000,7))
                
        def test_sample19 (self):
                self.assertEqual (2997, calc(3,999))

        def test_sample20 (self):
                self.assertEqual (-1, calc(3,1000))
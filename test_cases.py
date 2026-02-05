#!/usr/bin/python3

import unittest
from calc_mul import calc

# Run with testrunner so needs to be in file test_

class TestCalc (unittest.TestCase):

        def test_sample1 (self):
                self.assertEqual (21, calc(3,7))

        def test_sample2 (self):
                self.assertEqual (-1, calc(0,150))

        def test_sample3 (self):
                self.assertEqual (-1, calc('a','b'))

        def test_sample4 (self):
                self.assertEqual (-1, calc(0.1,999))
        
        def test_sample6 (self):
                self.assertEqual (998001, calc(999,999))
        def test_sample7 (self):
                self.assertEqual (1, calc(1,1))
        def test_sample8 (self):
                self.assertEqual (999, calc(1,999))
        def test_sample9 (self):
                self.assertEqual (999, calc(999,1))

        def test_sample10 (self):
                self.assertEqual (-1, calc(0,5))
        def test_sample11 (self):
                self.assertEqual (-1, calc(5,0))
        def test_sample12 (self):
                self.assertEqual (-1, calc(1000,5))
        def test_sample13 (self):
                self.assertEqual (-1, calc(5,1000))

        def test_sample14 (self):
                self.assertEqual (-1, calc(-5,10))
        def test_sample15 (self):
                self.assertEqual (-1, calc(10,-5))
        def test_sample16 (self):
                self.assertEqual (-1, calc(0.3,5))
        def test_sample17 (self):
                self.assertEqual (-1, calc(5,0.3))
        def test_sample18 (self):
                self.assertEqual (-1, calc('a',5))
        def test_sample19 (self):
                self.assertEqual (-1, calc(5,'b'))

        def test_sample20 (self):
                self.assertEqual (-1, calc(2**1000,5))
        def test_sample21 (self):
                self.assertEqual (-1, calc(5,2**1000))
        def test_sample22 (self):
                self.assertEqual (-1, calc(0.001**1000, 5))
        def test_sample23 (self):
                self.assertEqual (-1, calc(5,0.001**1000))
        def test_sample24 (self):
                for i in range(10):
                        self.assertEqual (50, calc(5,10))

        def test_sample25 (self):
                self.assertEqual (-1, calc(5, None))
        def test_sample26 (self):
                self.assertEqual (-1, calc(None, 5))
        def test_sample27 (self):
                self.assertEqual (-1, calc(None, None))
        def test_sample28 (self):
                self.assertEqual (-1, calc(True, True))
        def test_sample29 (self):
                self.assertEqual (-1, calc(False,False))
        def test_sample30 (self):
                self.assertEqual (-1, calc(5, True))
        def test_sample31 (self):
                self.assertEqual (-1, calc(True, 5))
        def test_sample32 (self):
                self.assertEqual (-1, calc(5, False))
        def test_sample33 (self):
                self.assertEqual (-1, calc(False, 5))
        

        def test_sample34 (self):#[4]を参照
                self.assertEqual (-1, calc(5,float('inf')))
        def test_sample35 (self):
                self.assertEqual (-1, calc(float('inf'),5))
        def test_sample36 (self):
                self.assertEqual (-1, calc(5,-float('inf')))
        def test_sample37 (self):
                self.assertEqual (-1, calc(-float('inf'),5))
        def test_sample38 (self):
                self.assertEqual (-1, calc(float('inf') - float('inf'),5))
        def test_sample39 (self):
                self.assertEqual (-1, calc(5,float('inf') - float('inf')))

        def test_sample40 (self):
                self.assertEqual (-1, calc(5,[3,1,4]))
        def test_sample41 (self):
                self.assertEqual (-1, calc([3,1,4],5))
        
        def test_sample42 (self):
                self.assertEqual (-1, calc("",""))
        def test_sample43 (self):
                self.assertEqual (-1, calc("",5))
        def test_sample44 (self):
                self.assertEqual (-1, calc(5,""))

        def test_sample45 (self):
                self.assertEqual (-1, calc("100", 5))
        def test_sample46 (self):
                self.assertEqual (-1, calc(5, "100"))
        def test_sample47 (self):
                self.assertEqual (50, calc(10.0, 5))
        def test_sample48 (self):
                self.assertEqual (50, calc(5,10.0))

        def test_sample49 (self):
                self.assertEqual (-1, calc(2,3.3))
        
        def test_sample50 (self):
                self.assertEqual (-1, calc(3.3,2))

        
        
        
        
        


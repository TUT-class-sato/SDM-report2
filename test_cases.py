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

# 1-
        def test_sample5 (self):
                self.assertEqual (1, calc(1,1))

        def test_sample6 (self):
                self.assertEqual (999, calc(1,999))

        def test_sample7 (self):
                self.assertEqual (999, calc(999,1))

        def test_sample8 (self):
                self.assertEqual (998001, calc(999,999))

        def test_sample9 (self):
                self.assertEqual (85094, calc(314,271))

# 2-
        def test_sample10 (self):
                self.assertEqual (-1, calc(1,0))

        def test_sample11 (self):
                self.assertEqual (-1, calc(1,1000))

        def test_sample12 (self):
                self.assertEqual (-1, calc(999,0))
        def test_sample13 (self):
                self.assertEqual (-1, calc(999,1000))
        def test_sample14 (self):
                self.assertEqual (-1, calc(314,99999999))
        def test_sample15 (self):
                self.assertEqual (-1, calc(0,1))
        def test_sample16 (self):
                self.assertEqual (-1, calc(1000,1))
        def test_sample17(self):
                self.assertEqual (-1, calc(0,999))
        def test_sample18 (self):
                self.assertEqual (-1, calc(1000,999))
        def test_sample19 (self):
                self.assertEqual (-1, calc(99999999,314))
        def test_sample20 (self):
                self.assertEqual (-1, calc(1,-100))
        def test_sample21 (self):
                self.assertEqual (-1, calc(-100,1))
# 3- 
        def test_sample22 (self):
                self.assertEqual (-1, calc(0,0))                
        def test_sample23 (self):
                self.assertEqual (-1, calc(0,1000))                
        def test_sample24 (self):
                self.assertEqual (-1, calc(1000,0))                
        def test_sample25 (self):
                self.assertEqual (-1, calc(1000,1000))                
        def test_sample26 (self):
                self.assertEqual (-1, calc(-1,-1))                
        def test_sample27 (self):
                self.assertEqual (-1, calc(-100,100000))                
        def test_sample28 (self):
                self.assertEqual (-1, calc(100000,-100))  
# 4-
        def test_sample29 (self):
                self.assertEqual (-1, calc(1,[1]))                              
        def test_sample30 (self):
                self.assertEqual (-1, calc(1,'1'))                              
        def test_sample31 (self):
                self.assertEqual (-1, calc(1,1.0))                              
        def test_sample32 (self):
                self.assertEqual (-1, calc(1,True))                              
        def test_sample33 (self):
                self.assertEqual (-1, calc(1,False))                              
        def test_sample34 (self):
                self.assertEqual (-1, calc([1],1))                              
        def test_sample35 (self):
                self.assertEqual (-1, calc('1',1))                              
        def test_sample36 (self):
                self.assertEqual (-1, calc(1.0,1))                              
        def test_sample37 (self):
                self.assertEqual (-1, calc(True,1))                              
        def test_sample38 (self):
                self.assertEqual (-1, calc(False,1))   

# 5-                           
        def test_sample39 (self):
                self.assertEqual (-1, calc(0,[1]))                              
        def test_sample40 (self):
                self.assertEqual (-1, calc(0,'1'))                              
        def test_sample41 (self):
                self.assertEqual (-1, calc(0,1.0))                              
        def test_sample42 (self):
                self.assertEqual (-1, calc(0,True))                              
        def test_sample43 (self):
                self.assertEqual (-1, calc(0,False))                              
        def test_sample44 (self):
                self.assertEqual (-1, calc([1],0))                              
        def test_sample45 (self):
                self.assertEqual (-1, calc('1',0))                              
        def test_sample46 (self):
                self.assertEqual (-1, calc(1.0,0))                              
        def test_sample47 (self):
                self.assertEqual (-1, calc(True,0))                              
        def test_sample48 (self):
                self.assertEqual (-1, calc(False,0))

# 6-                               
        def test_sample49 (self):
                self.assertEqual (-1, calc([1],[2]))                              
        def test_sample50 (self):
                self.assertEqual (-1, calc([1],'1'))                              
        def test_sample51 (self):
                self.assertEqual (-1, calc([1],1.0))                              
        def test_sample52 (self):
                self.assertEqual (-1, calc([1],True))                              
        def test_sample53 (self):
                self.assertEqual (-1, calc([1],False))                              
        def test_sample54(self):
                self.assertEqual (-1, calc('1',[1]))                              
        def test_sample55 (self):
                self.assertEqual (-1, calc('1','2'))                              
        def test_sample56(self):
                self.assertEqual (-1, calc('2',1.0))                              
        def test_sample57 (self):
                self.assertEqual (-1, calc('1',True))                              
        def test_sample58 (self):
                self.assertEqual (-1, calc('1',False))                              
        def test_sample59 (self):
                self.assertEqual (-1, calc(1.0,[1]))                              
        def test_sample60 (self):
                self.assertEqual (-1, calc(1.0,'1'))                              
        def test_sample61 (self):
                self.assertEqual (-1, calc(1.0,1.0))                              
        def test_sample62 (self):
                self.assertEqual (-1, calc(1.0,True))                              
        def test_sample63 (self):
                self.assertEqual (-1, calc(1.0,False))                              
        def test_sample64 (self):
                self.assertEqual (-1, calc(True,[1]))                              
        def test_sample65 (self):
                self.assertEqual (-1, calc(True,'1'))                              
        def test_sample66 (self):
                self.assertEqual (-1, calc(True,1.0))                              
        def test_sample67 (self):
                self.assertEqual (-1, calc(True,True))                              
        def test_sample68 (self):
                self.assertEqual (-1, calc(True, False))                              
        def test_sample69 (self):
                self.assertEqual (-1, calc(False,[1]))                              
        def test_sample70 (self):
                self.assertEqual (-1, calc(False,'1'))                              
        def test_sample71 (self):
                self.assertEqual (-1, calc(False,1.0))                              
        def test_sample72 (self):
                self.assertEqual (-1, calc(False,True))                              
        def test_sample73 (self):
                self.assertEqual (-1, calc(False,False))

                


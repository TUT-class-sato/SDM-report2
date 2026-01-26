#!/usr/bin/python3

import re
                
def calc(A,B):
        if (isinstance(A, int) and isinstance(B, int)): # 小数、数でないものを除外(C3, C5)
                if (1<=A and A<=999) and (1<=B and B<=999): # 1以上999以下に絞る(C1, C3, C4)
                        valid=True
                else:
                        valid=False
        else:
                valid=False
                
        if valid: # 条件を満たしているとき、
                ans=A*B
                return ans
        else:
                return -1
        
                
def main ():
	matchstring = ''
	while matchstring != 'end':
                A = input ('input A: ')
                B = input ('input B: ')
                print ('input A * input B = ', calc(A,B))

if __name__ == '__main__':
	main()

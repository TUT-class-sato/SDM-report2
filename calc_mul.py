#!/usr/bin/python3

import re
                
def calc(A,B):
        if isinstance(A, str) or isinstance(B, str):
                return -1
        ai=str(A)
        bi=str(B)
        p = re.compile(r'^\d+$')
        if p.match(ai) and p.match(bi):
                a=int(ai)
                b=int(bi)
                if 1<=a<=999 and 1<=b<=999:
                        valid=True
                else:
                        valid=False
        else:
                valid=False
                
        if valid:
                ans=a*b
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

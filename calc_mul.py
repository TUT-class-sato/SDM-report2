#!/usr/bin/python3

import re
                
def calc(A,B):
        ai=str(A)
        bi=str(B)
        p = re.compile('^\d+$')
        if not p.match(ai):
                valid=False
        elif not p.match(bi):
                valid=False
        else:
                a=float(ai)
                b=float(bi)
                if 1 <= a <= 999 and 1 <= b <= 999:
                        valid=True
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

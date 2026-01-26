#!/usr/bin/python3

import re
                
def calc(A,B):
        if isinstance(A, int) and isinstance(B, int):
                if 0<A<1000 and 0<B<1000:
                        ans = A*B
                        return ans
                else:
                        return -1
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

#!/usr/bin/python3
                
def calc(A,B):
        def is_number(x):
                try:
                        float(x)
                        return True
                except:
                        return False
        
        if is_number(A) and is_number(B):
                a=float(A)
                b=float(B)
                if a.is_integer() and b.is_integer() and 1<=a<=999 and 1<=b<=999:
                        valid=True
                else:
                        valid=False
        else:
                valid=False
                
        if valid:
                ans=int(a*b)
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

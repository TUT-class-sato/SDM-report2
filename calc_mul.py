#!/usr/bin/python3

def calc(A,B):
        if not (type(A) is int and type(B) is int):
                return -1

        if not (1 <= A <= 999) or not (1 <= B <= 999):
                return -1

        return A * B


def main ():
	matchstring = ''
	while matchstring != 'end':
                A = input ('input A: ')
                B = input ('input B: ')
                print ('input A * input B = ', calc(A,B))

if __name__ == '__main__':
	main()
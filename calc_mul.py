#! /usr/bin/python3

def calc(A, B):
    if not isinstance(A, int) or not isinstance(B, int):
        return -1
    ai = int(A)
    bi = int(B)
    if 1 <= ai <= 999 and 1 <= bi <= 999:
        return ai * bi
    else:
        return -1

def main():
    match_string = ''
    while match_string != 'end':
        A = input('input A: ')
        B = input('input B: ')
        print('input A * input B =', calc(A, B))


if __name__ == '__main__':
    main()


#!/usr/bin/python3

def calc(A, B):
    try:
        a = float(A)
        b = float(B)
    except (ValueError, TypeError):
        return -1

    if not a.is_integer() or not b.is_integer():
        return -1

    a = int(a)
    b = int(b)

    if 1 <= a <= 999 and 1 <= b <= 999:
        return a * b
    else:
        return -1


def main():
    while True:
        A = input('input A (end to quit): ')
        if A == 'end':
            break
        B = input('input B: ')
        print('input A * input B = ', calc(A, B))


if __name__ == '__main__':
    main()


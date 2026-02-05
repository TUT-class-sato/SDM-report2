#!/usr/bin/python3

def calc(A, B):
    try:
        # 整数に変換できるか確認
        a = int(A)
        b = int(B)
    except (ValueError, TypeError):
        return -1

    # 1〜999 の範囲チェック
    if a < 1 or a > 999 or b < 1 or b > 999:
        return -1

    return a * b


def main():
    matchstring = ''
    while matchstring != 'end':
        A = input('input A: ')
        B = input('input B: ')
        print('input A * input B = ', calc(A, B))


if __name__ == '__main__':
    main()

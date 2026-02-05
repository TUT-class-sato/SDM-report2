#!/usr/bin/python3
def calc(A, B):
    # 型チェック：A と B が整数型の場合のみ許可
    if not isinstance(A, int) or not isinstance(B, int):
        return -1
    # 範囲チェック（1〜999）
    if 1 <= A <= 999 and 1 <= B <= 999:
        return A * B
    else:
        return -1
def main():
    matchstring = ''
    while matchstring != 'end':
        A = input('input A: ')
        B = input('input B: ')
        # 入力は文字列なので、整数以外は -1
        try:
            A = int(A)
            B = int(B)
        except:
            print('input A * input B = ', -1)
            continue
        print('input A * input B = ', calc(A, B))
if __name__ == '__main__':
    main()

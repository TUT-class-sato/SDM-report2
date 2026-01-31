#!/usr/bin/python3

def calc(A, B):
    

    if not (isinstance(A, (int)) and isinstance(B, (int))):
        return -1


    try:
        # （小数・文字列・Noneなどはここで落ちる）
        a = int(A)
        b = int(B)
    except (ValueError, TypeError):
        return -1

    # 範囲チェック
    if not (1 <= a <= 999 and 1 <= b <= 999):
        return -1

    return a * b


def main():
    while True:
        a_input = input("input A: ").strip()
        if a_input.lower() == 'end':
            break
        b_input = input("input B: ").strip()
        result = calc(a_input, b_input)
        print(f"input A * input B = {result}")


if __name__ == '__main__':
    main()
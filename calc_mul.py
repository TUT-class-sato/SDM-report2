#!/usr/bin/python3
                
def calc(A, B):
    # 型チェック: 整数かどうか確認
    if not isinstance(A, int) or not isinstance(B, int):
        return -1
    
    # 範囲チェック: 1 <= A <= 999 かつ 1 <= B <= 999
    if not (1 <= A <= 999 and 1 <= B <= 999):
        return -1
    
    # 正常な場合: A × B を返す
    return A * B

                
def main():
    matchstring = ''
    while matchstring != 'end':
        try:
            A = input('input A: ')
            B = input('input B: ')
            
            # 入力を整数に変換
            A_int = int(A)
            B_int = int(B)
            
            print('input A * input B = ', calc(A_int, B_int))
        except ValueError:
            # 整数に変換できない場合
            print('input A * input B = ', -1)

if __name__ == '__main__':
    main()#!/usr/bin/python3
                
def calc(A, B):
    # 型チェック: 整数かどうか確認
    if not isinstance(A, int) or not isinstance(B, int):
        return -1
    
    # 範囲チェック: 1 <= A <= 999 かつ 1 <= B <= 999
    if not (1 <= A <= 999 and 1 <= B <= 999):
        return -1
    
    # 正常な場合: A × B を返す
    return A * B

                
def main():
    matchstring = ''
    while matchstring != 'end':
        try:
            A = input('input A: ')
            B = input('input B: ')
            
            # 入力を整数に変換
            A_int = int(A)
            B_int = int(B)
            
            print('input A * input B = ', calc(A_int, B_int))
        except ValueError:
            # 整数に変換できない場合
            print('input A * input B = ', -1)

if __name__ == '__main__':
    main()
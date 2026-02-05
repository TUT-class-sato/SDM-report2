#!/usr/bin/python3
import re

def calc(A, B):
    #型チェックintまたはfloat以外（文字列やリストなど）弾く [6]
    if not (isinstance(A, (int, float)) and isinstance(B, (int, float))):
        return -1

    #ブールの除外true,false
    if isinstance(A, bool) or isinstance(B, bool):
        return -1

    #floatの場合、整数値かどうかチェック
    if isinstance(A, float) and not A.is_integer():
        return -1
    if isinstance(B, float) and not B.is_integer():
        return -1

    #値の変換と範囲チェック
    try:
        a = int(A)
        b = int(B)
        
        #仕様1 <= a, b <= 999
        if 1 <= a and a <= 999:
            if 1 <= b and b<= 999:
                    return a * b
            else:
                return -1
        else:
             return -1
            
    except (ValueError, OverflowError):
        # 変換できない場合infなど[7]
        return -1
                
def main ():
	matchstring = ''
	while matchstring != 'end':
                A = input ('input A: ')
                B = input ('input B: ')
                print ('input A * input B = ', calc(A,B))

if __name__ == '__main__':
	main()

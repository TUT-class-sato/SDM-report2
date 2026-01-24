#!/usr/bin/python3

import re

def calc(A, B):
    # 文字列として受け取り、正規表現で「1文字以上の数字のみ」か判定する
    # これにより小数や文字を排除する
    p = re.compile(r'^[0-9]+$')
    
    if p.match(str(A)) and p.match(str(B)):
        a = int(A)
        b = int(B)
        # 各変数が独立して1〜999の範囲にあるか判定
        if 1 <= a <= 999 and 1 <= b <= 999:
            return a * b
        else:
            return -1
    else:
        # 数字以外（文字や小数）が含まれる場合は -1
        return -1        
                
def main ():
	matchstring = ''
	while matchstring != 'end':
                A = input ('input A: ')
                B = input ('input B: ')
                print ('input A * input B = ', calc(A,B))

if __name__ == '__main__':
	main()

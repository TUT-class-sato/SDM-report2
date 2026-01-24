#!/usr/bin/python3

import re
                
def calc(A,B):
        # 修正1: 入力型が文字列の場合は拒否（仕様：整数のみ）
        if isinstance(A, str) or isinstance(B, str):
                return -1
        ai=str(A)
        bi=str(B)
        # 修正2: 正規表現を ^\d+$ に変更（整数のみ、小数を許容しない）
        p = re.compile(r'^\d+$')
        # 修正3: orをandに変更（どちらとも整数でしか許容しない）
        if p.match(ai) and p.match(bi):
                a=int(ai)
                b=int(bi)
        # 修正4: 範囲チェックを修正
                # 修正前: if 0<a and a<b and b<1000:  （a<b要件は仕様にない）
                # 修正後: if 1<=a<=999 and 1<=b<=999:  （仕様通りの境界）
                if 1<=a<=999 and 1<=b<=999:
                        valid=True
                else:
                        valid=False
        else:
                valid=False
                
        if valid:
                ans=a*b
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

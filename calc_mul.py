#!/usr/bin/python3
import re

def calc(A,B):
        ai=str(A)
        bi=str(B)
        # 修正1: 整数のみを許容する正規表現に変更 (小数点は認めない)
        p = re.compile(r'^\d+$')
        
        # 修正2: 片方だけでなく「両方」が数値形式の場合のみ変換を行う (andに変更)
        if p.match(ai) and p.match(bi):
                a=int(ai) # floatではなくintに変換
                b=int(bi)
                
                # 修正3: a < b の制約を削除し、有効範囲(1-999)のみ判定
                if (1 <= a <= 999) and (1 <= b <= 999):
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
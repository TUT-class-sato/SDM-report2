#!/usr/bin/python3

import re

def calc(A,B):
        ai=str(A)
        bi=str(B)
        # 修正点1: 「整数のみ」→「小数も許可」するパターンに変更
        p = re.compile(r'^\d+$')   # 文字列全体が数字のみ

         # 修正点2: AもBも数値のときだけOK（andのまま）
        if p.match(ai) and p.match(bi):
         # 修正点3: int変換 → float変換（小数対応）
                a=int(ai)         # float → int
                b=int(bi)         # float → int
               # 修正点4: 範囲は 1〜999（a<b 条件は要件にないので削除）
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

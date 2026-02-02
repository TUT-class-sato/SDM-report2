#!/usr/bin/python3

import re

def calc(A, B):
    
    if type(A) is not int or type(B) is not int:
        return -1
    
    if A < 1 or A > 999 or B < 1 or B > 999:
        return -1
    
    return A * B

def main():
    while True:
        try:
            line_a = input('input A: ')
            if line_a == 'end': break
            line_b = input('input B: ')
            if line_b == 'end': break
            
            # 入力が数字文字列であることを確認後、数値に変換
            if line_a.isdigit() and line_b.isdigit():
                print('input A * input B = ', calc(int(line_a), int(line_b)))
            else:
                print('input A * input B = ', calc(line_a, line_b))
        except EOFError:
            break

if __name__ == '__main__':
    main()
'''
https://school.programmers.co.kr/learn/courses/30/lessons/84512
'''
# 풀이 (걍 털림...)
from itertools import product

def solution(word):
    alphabet = "AEIOU"
    words = []

    for length in range(1, 6):
        for chars in product(alphabet, repeat=length):
            words.append(''.join(chars))

    words.sort()

    return words.index(word) + 1
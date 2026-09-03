'''
https://school.programmers.co.kr/learn/courses/30/lessons/132265
'''
# Counter를 잘 활용하자!!
from collections import Counter

def solution(topping):
    left = set()
    right = Counter(topping)
    
    answer = 0
    
    for x in topping[:-1]:
        left.add(x)
        right[x] -= 1
        
        if right[x] == 0:
            del right[x]
        
        if len(left) == len(right):
            answer += 1
            
    return answer
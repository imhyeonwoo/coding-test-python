'''
https://school.programmers.co.kr/learn/courses/30/lessons/43165
'''
# DFS로 안 풀이 : 완전탐색
from itertools import product

def solution(numbers, target):    
    answer = 0
    
    for operation in product(['+', '-'], repeat = len(numbers)):
        total = 0
        for sign, num in zip(operation, numbers):
            if sign == '+':
                total += num
            else:
                total -= num
        
        if total == target:
            answer += 1
    
    return answer        

# DFS로 푼 풀이
def solution(numbers, target):
    def dfs(count, total):      # count:사용한 숫자 개수(index 역할도), total:현재까지 합
        # terminate condition : 숫자 모두 사용하면 target과 같은지 판단
        if count == len(numbers):
            if total == target:
                return 1
            return 0
        
        # 현재 숫자를 더하는 경우
        plus = dfs(count+1, total+numbers[count])
        
        # 현재 숫자를 빼는 경우
        minus = dfs(count+1, total-numbers[count])
        
        return plus + minus
    
    return dfs(0, 0)
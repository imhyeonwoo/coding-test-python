'''
https://school.programmers.co.kr/learn/courses/30/lessons/12906
'''
# 스택 공부 전 나의 풀이
def solution(arr):
    answer = []
    for i in range(len(arr)):
        if i == 0:
            answer.append(arr[i])
        else:
            if arr[i-1] != arr[i]:
                answer.append(arr[i])
    return answer

# 스택 공부 후 풀이
def solution(arr):
    stack = []
    for i in arr:
        if not stack or stack[-1] != i:
            stack.append(i)
    return stack
'''
현재 값을 추가해도되는 상황 : 2가지
1. 스택이 비어있음
    - 현재 값과 비교할 대상 자체가 없음
2. 마지막 값과 현재 값이 다름
    - 마지막 값(stack의 top) == stack[-1]
'''
'''
https://school.programmers.co.kr/learn/courses/30/lessons/12909
'''
def solution(s):
    stack = []
    for ch in s:
        if ch == "(":
            stack.append(ch)    # stack 안에는 "("만 넣기
        else:   # ch == ")"
            if not stack:   # 짝이 없는 경우
                return False
            stack.pop()
    return len(stack) == 0
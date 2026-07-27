'''
() [] {}들이 섞여 있는 문제라면?

판단 기준은:
최근에 열린 것이 먼저 닫혀야 하는가?
- 여러 종류의 괄호라면 스택 위와 현재 닫는 괄호가 맞는지도 확인해야 함
'''
# 풀이
def solution(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:
            if not stack:
                return False

            if stack[-1] != pairs[ch]:
                return False

            stack.pop()

    return not stack
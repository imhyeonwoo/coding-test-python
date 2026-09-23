'''
https://school.programmers.co.kr/learn/courses/30/lessons/12973
'''
# 처음에 잘못된 풀이
def solution(s): 
    stack = [s[0]] 
    for i in range(1, len(s)): 
        temp = stack[-1] 
        if s[i] != temp: 
            stack.append(s[i]) 
        else:
            stack.pop()         # stack 비어있으면 오류
        print(stack)

# 수정된 풀이
def solution(s):
    stack = [s[0]]
    
    for i in range(1, len(s)):
        # print(stack)
        if stack and stack[-1] == s[i]:
            stack.pop()
        else:
            stack.append(s[i])
    
    return 0 if stack else 1

'''     stack 기본 패턴
if 현재 값이 stack의 top과 짝:
    stack.pop()
else:
    stack.append(현재 값)
'''
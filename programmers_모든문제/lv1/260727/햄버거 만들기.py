'''
https://school.programmers.co.kr/learn/courses/30/lessons/133502
'''
# 비효율적이라 시간 초과한 나의 코드
def solution(ingredient):
    stack = ""
    str_ingredient = ""
    for i in ingredient:
        str_ingredient += str(i)
    # print("1231" in str_ingredient)
    
    cnt = 0
    for i in str_ingredient:
        stack += i
        if "1231" in stack:
            # print(stack)
            cnt += 1
            stack = stack[:len(stack)-4]
    return cnt

# 개선 코드
def solution(ingredient):
    stack = []
    cnt = 0

    for item in ingredient:
        stack.append(item)

        if len(stack) >= 4 and stack[-4:] == [1, 2, 3, 1]:
            cnt += 1
            del stack[-4:]

    return cnt
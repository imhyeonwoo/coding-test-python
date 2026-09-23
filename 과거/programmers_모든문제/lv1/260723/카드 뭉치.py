'''
https://school.programmers.co.kr/learn/courses/30/lessons/159994
맞춤
'''
# 풀이
from collections import deque

def solution(cards1, cards2, goal):
    cards1 = deque(cards1)
    cards2 = deque(cards2)
    q_goal = deque(goal)
    
    while q_goal:
        g = q_goal.popleft()
        # print(f"g: {g}, cards1: {cards1}, cards2: {cards2}")
        if cards1 and g == cards1[0]:
            # print(f"{g}가 cards1에 있음 : {cards1[0]}")
            cards1.popleft()
        elif cards2 and g == cards2[0]:
            # print(f"{g}가 cards2에 있음 : {cards2[0]}")
            cards2.popleft()
        else:
            # print("없음...")
            return "No"
    return "Yes"

# GPT가 개선해준 코드
from collections import deque

def solution(cards1, cards2, goal):
    cards1 = deque(cards1)
    cards2 = deque(cards2)

    for target in goal:
        if cards1 and target == cards1[0]:
            cards1.popleft()
        elif cards2 and target == cards2[0]:
            cards2.popleft()
        else:
            return "No"

    return "Yes"
'''

투 포인터(Two Pointer)
'''
# 풀이
def solution(people, limit):
    people.sort()

    light = 0
    heavy = len(people) - 1
    boat = 0

    while light <= heavy:
        if people[light] + people[heavy] <= limit:
            light += 1

        heavy -= 1
        boat += 1

    return boat

# deque 사용 풀이
from collections import deque

def solution(people, limit):
    people = deque(sorted(people))
    boats = 0

    while people:
        light = people[0]   # 가장 가벼운 사람
        heavy = people[-1]  # 가장 무거운 사람

        if light + heavy <= limit:
            people.popleft()  # 가벼운 사람 탑승

        people.pop()           # 무거운 사람은 항상 탑승
        boats += 1

    return boats
'''
https://school.programmers.co.kr/learn/courses/30/lessons/42860/solution_groups?language=python3
도저히 이해가 안됨...
'''
def solution(name):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    vertical_count = 0

    for ch in name:
        target_index = alphabet.index(ch)
        up = target_index
        down = 26 - target_index
        vertical_count += min(up, down)

    horizontal_count = len(name) - 1

    for i in range(len(name)):
        next_index = i + 1

        while next_index < len(name) and name[next_index] == "A":
            next_index += 1

        horizontal_count = min(
            horizontal_count,
            i * 2 + len(name) - next_index,
            i + (len(name) - next_index) * 2
        )

    return vertical_count + horizontal_count
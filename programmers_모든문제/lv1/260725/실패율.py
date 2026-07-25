'''
https://school.programmers.co.kr/learn/courses/30/lessons/42889
'''
# ========== 틀린 나의 풀이 ==========
def solution(N, stages):
    count = {}  # 각 스테이지 도전 중인 사람 수
    for s in stages:
        count[s] = count.get(s, 0) + 1
    
    for i in range(1, N + 2):
        if i not in count.keys():
            count[i] = 0
    # print(count)
    
    num = len(stages)
    temp = []
    for i in range(1, N + 1):
        # print(f"{count[i]}/{num}", end = " ")
        # num -= count[i]
        if num != 0:
            temp.append(count[i] / num)
        num -= count[i]
    
    # print()
    # print(temp)
    
    failure = {}
    for i, pr in enumerate(temp):
        failure[i + 1] = pr
    # print(failure)
    # print(sorted(failure.keys(), key=lambda x: failure[x], reverse=True))
    return sorted(failure.keys(), key=lambda x: failure[x], reverse=True)

# ========== 현재 구조를 유지한 최소 수정 코드 ==========
def solution(N, stages):
    count = {}  # 각 스테이지에 멈춰 있는 사람 수

    for s in stages:
        count[s] = count.get(s, 0) + 1

    for i in range(1, N + 1):
        if i not in count:
            count[i] = 0

    num = len(stages)
    temp = []

    for i in range(1, N + 1):
        if num != 0:
            temp.append(count[i] / num)
        else:
            temp.append(0)

        num -= count[i]

    failure = {}

    for i, pr in enumerate(temp):
        failure[i + 1] = pr

    return sorted(
        failure.keys(),
        key=lambda x: failure[x],
        reverse=True
    )

# ========== 조금 더 간결하게 개선한 코드 ==========
def solution(N, stages):
    count = {}

    for s in stages:
        count[s] = count.get(s, 0) + 1

    for i in range(1, N + 1):
        if i not in count:
            count[i] = 0

    num = len(stages)
    failure = {}

    for i in range(1, N + 1):
        if num != 0:
            failure[i] = count[i] / num
        else:
            failure[i] = 0

        num -= count[i]

    return sorted(
        failure.keys(),
        key=lambda x: failure[x],
        reverse=True
    )
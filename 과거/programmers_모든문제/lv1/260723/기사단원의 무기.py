'''
https://school.programmers.co.kr/learn/courses/30/lessons/136798
'''
# 나의 풀이 : 시간 초과(점수 : 66.7 / 100.0)
def count_factor(n):
    cnt = 0
    for i in range(1, n+1):
        if n % i == 0:
            cnt += 1
    return cnt

def solution(number, limit, power):
    attacks = [count_factor(i) for i in list(range(1, number + 1))]
    
    answer = 0
    for attack in attacks:
        if attack > limit:
            answer += power
        else:
            answer += attack
    return answer

# 수정 풀이 1
def count_factor(n):
    cnt = 0

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i * i == n:
                cnt += 1
            else:
                cnt += 2

    return cnt


def solution(number, limit, power):
    attacks = [count_factor(i) for i in range(1, number + 1)]

    answer = 0

    for attack in attacks:
        if attack > limit:
            answer += power
        else:
            answer += attack

    return answer

# 수정 풀이 2
def count_factor(n):
    cnt = 0

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i * i == n:
                cnt += 1
            else:
                cnt += 2

    return cnt


def solution(number, limit, power):
    answer = 0

    for knight in range(1, number + 1):
        attack = count_factor(knight)

        if attack > limit:
            answer += power
        else:
            answer += attack

    return answer
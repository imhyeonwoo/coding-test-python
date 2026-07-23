'''
https://school.programmers.co.kr/learn/courses/30/lessons/12921
Big-O가 같아도 조기 종료 여부에 따라 실제 실행 시간은 크게 달라질 수 있다!!
'''
# 시간 초과한 나의 풀이
def count_factor(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if i * i == n:
                count += 1
            else:
                count += 2
    return count

def solution(n):
    answer = 0
    for i in range(2, n + 1):
        if count_factor(i) == 2:
            answer += 1
    return answer

# 시간 초과 방지를 위해 어쩔 수 없이
def count_factor(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if i * i == n:
                count += 1
                if count > 2:
                    return -1
            else:
                count += 2
                if count > 2:
                    return -1
    return 1

def solution(n):
    answer = 0
    for i in range(2, n + 1):
        if count_factor(i) == 1:
            answer += 1
    return answer

# ================ 모범 ================
def is_prime(n):
    count = 0

    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 1 if i * i == n else 2

            if count > 2:
                return False

    return True


def solution(n):
    answer = 0

    for i in range(2, n + 1):
        if is_prime(i):
            answer += 1

    return answer
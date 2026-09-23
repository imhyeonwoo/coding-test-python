# https://school.programmers.co.kr/learn/courses/30/lessons/42839

from itertools import permutations

def is_prime(num):
    cnt = 0
    
    if num < 2:
        return False
    
    for i in range(1, int(num**0.5)+1):
        if num % i == 0:
            if i**2 == num:
                cnt += 1
            else:
                cnt += 2
    
    return (cnt == 2)

def solution(numbers):
    N = len(numbers)
    num_list = [ch for ch in numbers]
    prime_set = set()
    
    answer = 0
    
    for i in range(1, N+1):
        for case in permutations(num_list, i):
            temp = int(''.join(case))
            if is_prime(temp) and temp not in prime_set:
                prime_set.add(temp)
                answer += 1
    
    return answer
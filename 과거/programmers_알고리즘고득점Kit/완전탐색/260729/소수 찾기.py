'''
https://school.programmers.co.kr/learn/courses/30/lessons/42839
'''
from itertools import permutations

def find_prime(n):
    if n < 2:
        return False
    
    cnt = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if i**2 == n:
                cnt += 1
            else:
                cnt += 2
                
    return cnt == 2

def solution(numbers):
    num_list = [ch for ch in numbers]
    
    possibles = set()
    for i in range(1, len(num_list) + 1):
        for perm in permutations(num_list, i):
            # possibles.add(''.join(perm))
            possibles.add(int(''.join(perm)))
    
    answer = 0
    for num in possibles:
        if find_prime(num):
            answer += 1
            
    return answer
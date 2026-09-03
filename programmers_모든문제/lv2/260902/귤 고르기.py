'''
https://school.programmers.co.kr/learn/courses/30/lessons/138476
'''
# 틀린 나의 풀이 : 아깝
def solution(k, tangerine):
    num = {}
    for tan in tangerine:
        num[tan] = num.get(tan, 0) + 1
    
    # print(num.items())  # dict_items([(1, 1), (3, 2), (2, 2), (5, 2), (4, 1)])
    # print(sorted(num.items(), key = lambda x: x[1], reverse = True))
    
    counts = sorted(num.values(), reverse = True)
    # print(counts)
    
    cnt = 0
    
    for i, x in enumerate(counts):
        if cnt >= k:
            return i
            break
        cnt += x

# 수정된 풀이
def solution(k, tangerine):
    num = {}
    for tan in tangerine:
        num[tan] = num.get(tan, 0) + 1
    
    counts = sorted(num.values(), reverse = True)
    
    cnt = 0
    
    for i, x in enumerate(counts):
        cnt += x
        if cnt >= k:
            return i + 1
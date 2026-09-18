import heapq as hq

def solution(n, works):
    '''
    4 3 3 / n=4
    - 제일 큰 숫자인 4에서 1 빼기 -> 3 3 3 / n=3
    - 제일 큰 숫자인 3에서 1 빼기 -> 3 3 2 / n=2
    - 제일 큰 숫자인 3에서 1 빼기 -> 3 2 2 / n=1
    - 제일 큰 숫자인 3에서 1 빼기 -> 2 2 2 / n=0
    '''
    max_heap = []
    
    for work in works:
        hq.heappush(max_heap, -work)
    
    # print(max_heap)
    
    while n > 0:
        largest = -hq.heappop(max_heap)
        if largest > 0:
            largest -= 1
        hq.heappush(max_heap, -largest)
        n -= 1
    
    result = 0
    while max_heap:
        largest = hq.heappop(max_heap)
        result += largest*largest
    
    return result


# 최적화 -> largest == 0이면 바로 return 0
import heapq as hq

def solution(n, works):
    max_heap = [-work for work in works]
    hq.heapify(max_heap)

    while n > 0:
        largest = -hq.heappop(max_heap)

        if largest == 0:
            return 0

        largest -= 1
        hq.heappush(max_heap, -largest)

        n -= 1

    result = 0

    while max_heap:
        work = hq.heappop(max_heap)
        result += work * work

    return result
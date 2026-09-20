'''
https://school.programmers.co.kr/learn/courses/30/lessons/142085
'''
def solution(n, k, enemy):
    if k >= len(enemy):
        return len(enemy)
    
    '''
    [4, 2, 4, 5, 3, 3, 1]
    n=7
    4 -> n=3
    2 -> n=1
    4 -> n=-3 -> 현재까지 [4,2,4] -> 이 중 제일 큰 값에 무적권 사용(k=2) -> n += 4 -> n=1
    5 -> n=-4 -> [5] -> k=1 -> n += 5 -> 1
    3 -> n=-2 -> 
    '''
    import heapq as hq
    
    max_heap = []
    count = 0
    
    for attack in enemy:
        n -= attack
        hq.heappush(max_heap, -attack)
        
        if n < 0:   # 죽을 수도 있을 때
            if k > 0:   # 무적권이 있다면
                recover = -hq.heappop(max_heap) # 제일 이득인 순간 찾아서 그때만큼 회복
                n += recover    # 회복하고
                k -= 1          # 무적권 하나 소모
                if n < 0:   # 회복해도 죽으면 끝
                    break
            else:       # n<0인데 무적권 없으면 그냥 끝
                break
        
        count += 1
        
    return count
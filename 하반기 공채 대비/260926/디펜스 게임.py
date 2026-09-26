# https://school.programmers.co.kr/learn/courses/30/lessons/142085
# heapq는 기본적으로 최소힙!! -> 최댓값이 필요하면 최대힙 사용!!

# 틀린 풀이
import heapq as hq

def solution(n, k, enemy):
    '''
    n = 7, k = 3
    [4, 2, 4, 5, 3, 3, 1]
    
    1. 4 -> n=3, k=3
    2. 2 -> n=1, k=3
    3. 4 -> n=-3 -> 이때 무적권 사용? -> 지금 포함 이전에 가장 피해 컸던 순간에 사용 -> n+=4(3라운드) -> n=1, k=2
    4. 5 -> n=-4 -> n+=5(4라운드) -> n=1, k=1
    5. 3 -> n=-2 -> n+=4(1라운드) -> n=2, k=0
    6. 3 -> n=-1 -> k=0이므로 최대 5라운드
    
    - 결과론적으로 1,3,4 때 사용
    '''
    heap = []
    cnt = 0
    
    for damage in enemy:
        n -= damage
        hq.heappush(heap, damage)
        
        if n > 0:
            cnt += 1
            
        else:
            if heap and k > 0:
                biggest = hq.heappop(heap)
                n += damage
                if n >= 0:
                    cnt += 1
                    k -= 1
                else:
                    break
            else:
                break
    
    return cnt


# 수정 풀이
import heapq as hq

def solution(n, k, enemy):
    '''
    n = 7, k = 3
    [4, 2, 4, 5, 3, 3, 1]
    
    1. 4 -> n=3, k=3
    2. 2 -> n=1, k=3
    3. 4 -> n=-3 -> 이때 무적권 사용? -> 지금 포함 이전에 가장 피해 컸던 순간에 사용 -> n+=4(3라운드) -> n=1, k=2
    4. 5 -> n=-4 -> n+=5(4라운드) -> n=1, k=1
    5. 3 -> n=-2 -> n+=4(1라운드) -> n=2, k=0
    6. 3 -> n=-1 -> k=0이므로 최대 5라운드
    
    - 결과론적으로 1,3,4 때 사용
    '''
    heap = []
    cnt = 0
    
    for damage in enemy:
        n -= damage
        hq.heappush(heap, -damage)
        
        if n >= 0:
            cnt += 1
            
        else:
            if heap and k > 0:
                biggest = -hq.heappop(heap)
                n += biggest
                if n >= 0:
                    cnt += 1
                    k -= 1
                else:
                    break
            else:
                break
    
    return cnt
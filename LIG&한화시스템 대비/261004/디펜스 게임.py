import heapq as hq

def solution(n, k, enemy):
    cnt = 0
    heap = []
    
    for damage in enemy:
        n -= damage
        hq.heappush(heap, -damage)
        
        if n >= 0:
            cnt += 1
        else:
            if k > 0:
                if heap:
                    n += (-hq.heappop(heap))
                    k -= 1
                    cnt += 1
                else:
                    break
            else:
                break
    
    return cnt
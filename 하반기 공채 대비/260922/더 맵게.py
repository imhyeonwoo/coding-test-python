import heapq as hq

def solution(scoville, K):
    hq.heapify(scoville)
    
    count = 0
    
    while scoville[0] < K:
        if len(scoville) < 2:
            return -1
        
        first = hq.heappop(scoville)
        second = hq.heappop(scoville)
               
        hq.heappush(scoville, first + 2*second)
        
        count += 1
    
    # print(scoville)
    
    return count
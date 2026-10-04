import heapq as hq

def solution(scoville, K):
    hq.heapify(scoville)
    cnt = 0
    
    while scoville[0] < K:
        if len(scoville) >= 2:
            first = hq.heappop(scoville)
            second = hq.heappop(scoville)
            hq.heappush(scoville, first + second * 2)
            cnt += 1
        else:
            return -1
    
    return cnt
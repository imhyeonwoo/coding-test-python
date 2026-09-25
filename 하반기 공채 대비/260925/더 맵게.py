import heapq as hq

def solution(scoville, K):
    # 모든 음식 >= K    ->     최솟값 >= K
    # 매번 가장 작은 두 개 필요 -> heap
    
    hq.heapify(scoville)
    
    cnt = 0
    
    while scoville[0] < K:
        # scoville[0]을 특별한 방법 사용할려면 힙 안에 최소 2개는 필요함
        if len(scoville) >= 2:
            first = hq.heappop(scoville)
            second = hq.heappop(scoville)
            hq.heappush(scoville, first + second * 2)
            cnt += 1
        else:
            return -1
        
    return cnt
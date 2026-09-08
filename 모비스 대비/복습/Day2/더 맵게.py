# 풀이1
import heapq

def solution(scoville, K):
    '''
    최솟값 2개가 필요함 -> heapq.heappop 2번?
    heap으로 만들어버리면 -> 최솟값만 K 이상인지 비교하면 됨
    '''
    heapq.heapify(scoville)
    answer = 0
    # print(scoville)
    # print()
    
    while len(scoville) >= 2 and scoville[0] < K:
        smallest = heapq.heappop(scoville)
        smallest += 2 * heapq.heappop(scoville)
        
        heapq.heappush(scoville, smallest)
        # print(scoville)
        answer += 1
    
    if scoville[0] < K:
        return -1
    
    return answer

# 풀이2
import heapq

def solution(scoville, K):
    heapq.heapify(scoville)
    answer = 0

    while scoville[0] < K:
        if len(scoville) < 2:
            return -1

        smallest = heapq.heappop(scoville)
        smallest += 2 * heapq.heappop(scoville)

        heapq.heappush(scoville, smallest)
        answer += 1

    return answer
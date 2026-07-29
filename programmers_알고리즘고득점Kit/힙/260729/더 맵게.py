'''
https://school.programmers.co.kr/learn/courses/30/lessons/42626
'''
# 틀린 나의 풀이 (점수 : 87.1 / 100.0)
import heapq

def solution(scoville, K):
    N = len(scoville)
    heapq.heapify(scoville)
    # print(scoville)
    
    temp = []
    while scoville:
        smallest = heapq.heappop(scoville)
        if smallest < K:
            smallest += 2 * heapq.heappop(scoville)
            heapq.heappush(scoville, smallest)
        else:
            temp.append(smallest)
    # print(temp)
    
    return N - len(temp)

'''
피드백 :
문제점 요약:
- smallest < K일 때 두 번째 값을 바로 pop 하는데, 힙에 원소가 하나뿐이면 IndexError가 납니다.
- temp에 K 이상인 값을 모아두고 마지막에 N - len(temp)를 반환하는 방식은 “섞은 횟수”를 구하는 방법이 아닙니다(섞은 횟수를 세지 않음).
- 불가능한 경우(-1) 처리가 없음.

힌트(해결 방향):
- 루프 조건을 "현재 힙의 최솟값 < K"로 하고, 반복마다 힙 크기가 2 이상인지 먼저 확인하세요. 그렇지 않으면 -1을 반환해야 합니다.
- 섞을 때마다 카운터를 하나씩 증가시키고, temp처럼 따로 모으지 말고 힙에 결과를 다시 넣어 계속 진행하세요.
- 최종 반환값은 섞은 횟수입니다.
'''

# 수정된 풀이
import heapq

def solution(scoville, K):
    count = 0
    heapq.heapify(scoville)

    while len(scoville) >= 2 and scoville[0] < K:
        smallest = heapq.heappop(scoville)
        smallest += 2 * heapq.heappop(scoville)

        heapq.heappush(scoville, smallest)
        count += 1

    if scoville[0] < K:
        return -1

    return count
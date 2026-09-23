# 힙에 숫자 하나만 넣는 게 아니라 (우선순위, 데이터) 형태의 튜플도 넣을 수 있다.
import heapq

heap = []

heapq.heappush(heap, (3, "작업 A"))
heapq.heappush(heap, (1, "작업 B"))
heapq.heappush(heap, (2, "작업 C"))

while heap:
    print(heapq.heappop(heap))
# Python은 튜플을 비교할 때 첫 번째 값부터 비교하기 때문에 1이 가장 작은 작업이 먼저 나옴
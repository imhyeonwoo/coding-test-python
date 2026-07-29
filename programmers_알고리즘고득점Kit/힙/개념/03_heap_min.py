# heap[0] vs heapq.heappop(heap)
import heapq

heap = []

heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)
heapq.heappush(heap, 1)

print(heap)
print(heap[0])
'''
최소 힙은 규칙 : 부모 <= 자식
- 따라서, 가장 위쪽 루트가 전체 최솟값
- 리스트에서는 그 루트가 바로 : heap[0]에 저장
'''

# 예시
'''
문제에서 이런 상황일 때:
현재 가장 작은 값이 얼마인지 확인하고 싶다.
그런데 아직 제거하면 안 된다.
'''
if heap[0] < 10:
    x = heapq.heappop(heap)
    print(x)
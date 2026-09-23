# heapq.heappop() : 힙에서 가장 작은 값을 제거하고 꺼냄
import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)
heapq.heappush(heap, 1)

print(heap)

x = heapq.heappop(heap)
print(x)
print(heap)
print()

heap = []
for x in [5, 2, 8, 1, 4]:
    heapq.heappush(heap, x)
print(heap)

print(heap[0])  # 최솟값인 root에 접근하고 읽기만할 뿐, 제거는 하지 않음

while heap:
    print(heapq.heappop(heap), heap)
'''
그냥 .pop(0)하면 안됨   (0인 이유는 최솟값이 있는 인덱스가 0이라)
- 왜냐하면 그냥 pop()은 heappop()과 달리 최솟값 제거하고 힙 구조 유지 못함
- 반면 heappop()은 최솟값을 제거한 뒤 남은 원소들을 재배치해서 힙 구조를 다시 유지
'''
# Python의 heapq는 기본적으로 최소힙(Min Heap)
# 최대힙(Max Heap)을 만들기 위해서는 값의 부호를 바꾸어준다
    # 꺼낼 때는 부호 다시 바꿔주면됨
import heapq

heap = []
max_heap = []

arr = [5, 2, 8, 1]

for x in arr:
    heapq.heappush(heap, x)
    heapq.heappush(max_heap, -x)

print(heap)
print(max_heap)

while heap:
    print(heapq.heappop(heap), end = " ")
print()
while max_heap:
    print(-heapq.heappop(max_heap), end = " ")  # 원래 값이 필요하므로 출력 시 다시 부호 바꿔주기
print()

arr = [2, 5, 7, 1, 9, 21]
max_heap = [-x for x in arr]
heapq.heapify(max_heap)
print(max_heap)

print(f"최댓값 : {-max_heap[0]}")
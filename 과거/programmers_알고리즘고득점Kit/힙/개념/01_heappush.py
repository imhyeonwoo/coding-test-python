# heap : 여러 데이터 중에서 가장 작은 값이나 가장 큰 값을 빠르게 꺼내기 위한 자료구조
import heapq

heap = []

# heappush : 힙에 새로운 값 추가
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)

print(heap) # 5 → 2 → 8 순서로 넣었지만, 2가 최솟값이기 때문에 힙의 맨 앞에 온다.

heapq.heappush(heap, 1)
print(heap) # [1, 2, 8, 5] -> 정렬은 x
'''
        1
      /   \
     2     8
    /
   5
- 위의 트리처럼 최소힙(Min Heap) 규칙은 만족
'''
# 원본 heap 자체를 변경하고 별도의 값을 반환하지 않는다.
print(heapq.heappush(heap, 10)) # None

'''
append()
→ 그냥 뒤에 추가

heappush()
→ 추가 + "힙 구조 유지"
'''
# heapq.heapify(리스트) : 이미 만들어져 있는 일반 리스트를 한 번에 힙으로 바꾸기
'''
전체 정렬하는 것 X
기존에 존재하는 리스트를 최소힙으로 바꾸기 O
'''
import heapq

# 기존
heap = []
for x in [5, 2, 8, 1, 4]:
    heapq.heappush(heap, x)
print(heap)

# heapify 사용
arr = [5, 2, 8, 1, 4]

# 잘못 사용한 방법
heap = heapq.heapify(arr)
print(heap)

# 올바를 사용법
heapq.heapify(arr)      # 정렬에서 .sort()와 sorted() 차이 느낌
print(arr)

'''
                        <여기까지 Review>
heappush()
→ 힙에 값 하나 추가

heappop()
→ 최솟값 꺼내기

heap[0]
→ 최솟값 확인

heapify()
→ 일반 리스트 전체를 힙으로 변환
'''
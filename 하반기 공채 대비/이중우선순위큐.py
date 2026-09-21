'''
https://school.programmers.co.kr/learn/courses/30/lessons/42628
'''
# 힙 두 개를 만드는 것보다 한쪽 힙에서 삭제한 원소를 다른 힙에서도 삭제된 것으로 처리하는 것이 핵심

# 나의 틀린 코드
import heapq as hq

def solution(operations):
    # max_heap, min_heap 둘 다 구현??
    max_heap = []
    min_heap = []
    
    for operation in operations:
        command, num = operation.split()
        num = int(num)
        # 삽입 명령
        if command == 'I':
            hq.heappush(max_heap, -num)
            hq.heappush(min_heap, num)
        elif command == 'D' and num == 1 and max_heap:
            largest = -hq.heappop(max_heap)
        elif command == 'D' and num == -1 and min_heap:
            smallest = hq.heappop(min_heap)
        else:
            continue
                
    print(max_heap)
    print(min_heap)

# 수정 코드
import heapq as hq

def solution(operations):
    max_heap = []
    min_heap = []

    i = 0
    deleted = set()

    size = 0

    for operation in operations:
        command, num = operation.split()
        num = int(num)

        # 삽입 명령
        if command == 'I':
            hq.heappush(max_heap, (-num, i))
            hq.heappush(min_heap, (num, i))

            i += 1
            size += 1

        # 최댓값 삭제
        elif command == 'D' and num == 1:

            if size == 0:
                continue

            # 이미 삭제된 원소 정리
            while max_heap and max_heap[0][1] in deleted:
                hq.heappop(max_heap)

            # 실제 최댓값 삭제
            largest, idx = hq.heappop(max_heap)
            deleted.add(idx)

            size -= 1

        # 최솟값 삭제
        elif command == 'D' and num == -1:

            if size == 0:
                continue

            # 이미 삭제된 원소 정리
            while min_heap and min_heap[0][1] in deleted:
                hq.heappop(min_heap)

            # 실제 최솟값 삭제
            smallest, idx = hq.heappop(min_heap)
            deleted.add(idx)

            size -= 1

    # 실제 큐가 비어 있는 경우
    if size == 0:
        return [0, 0]

    # 최종 반환 전 삭제된 원소 정리
    while max_heap and max_heap[0][1] in deleted:
        hq.heappop(max_heap)

    while min_heap and min_heap[0][1] in deleted:
        hq.heappop(min_heap)

    return [-max_heap[0][0], min_heap[0][0]]
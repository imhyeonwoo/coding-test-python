# 리스트 정렬과 힙의 차이

# 1. 리스트 정렬
numbers = [5, 2, 8, 1, 4]
numbers.sort()              # 리스트 전체가 완전히 정렬
print(numbers)
''' 아래와 같이 모든 값의 순서를 알아야할 때는 리스트 정렬이 적합 '''
print(numbers[0])   # 최솟값
print(numbers[1])   # 두번째 작은 값
print(numbers[-1])  # 최댓값

# 2. 힙
import heapq
numbers = [5, 2, 8, 1, 4]
heapq.heapify(numbers)      # 전체가 정렬된 것은 아니지만, 맨 앞은 항상 최솟값
print(numbers)
print(numbers[0])
# 최솟값 꺼내면 다음 최솟값이 다시 맨 앞에 옴
heapq.heappop(numbers)
print(numbers)

'''
sort()
→ 모든 원소를 완전히 정렬

heap
→ 전체 정렬은 하지 않고 루트의 최솟값만 보장
'''

# 리스트에 값 계속 넣는 경우
numbers = [2, 5, 8, 1]
print(numbers)      # [2, 5, 8, 1]
numbers.sort()
print(numbers)      # [1, 2, 5, 8]
numbers.append(3)
print(numbers)      # [1, 2, 5, 8, 3]
''' 매번 sort 다시 해줘야함... '''
numbers.sort()
print(numbers)

# 힙의 경우에는??
numbers = [2, 5, 8, 1]
heapq.heapify(numbers)
print(numbers)
heapq.heappush(numbers, 3)
print(numbers)  # [1, 2, 8, 5, 3] -> 정렬은 되어있지 않지만 최소힙의 규칙은 만족
'''
최소 힙의 규칙은 : 부모 ≤ 자식
        1
      /   \
     2     8
    / \
   5   3
'''
heapq.heappop(numbers)
print(numbers)
'''
        2
      /   \
     3     8
    /
   5
'''
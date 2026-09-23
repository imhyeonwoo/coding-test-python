# queue : FIFO(First In, First Out)
'''
큐는 한쪽(뒤)에서 데이터를 넣고, 반대쪽(앞)에서 데이터를 빼는 자료구조
- 일반적으로 collections.deque 라이브러리 사용
  from collections import deque
'''
from collections import deque

queue = deque()

# 뒤에 데이터 넣기 : .append()
queue.append("A")
queue.append("B")
queue.append("C")

print(queue)
print(type(queue))  # <class 'collections.deque'>

# 앞에서 데이터 꺼내기 : .popleft()
value = queue.popleft()
print(value)
print(queue)

# 뒤를 오른쪽, 앞을 왼쪽이라고 생각하기!!!

'''             <deque : double-ended queue>
- 양쪽 끝을 사용할 수 있는 큐이다
- 양쪽에서 넣고 뺄 수 있음
.pop() : 오른쪽(뒤)에서 데이터 꺼내기 가능하긴 함
.appendleft() : 왼쪽(앞)에 데이터 넣기 가능하긴 함
    - 코테에서는 쓰일 일 없다고 보면됨
'''

'''
                <왜 리스트로 큐를 만들면 안 좋은가?>
- 첫 번째 원소를 제거한 뒤 나머지 원소를 모두 앞으로 이동시켜야 한다
'''
queue = []

queue.append(10)
queue.append(20)
queue.append(30)

value = queue.pop(0)    # pop(인덱스)
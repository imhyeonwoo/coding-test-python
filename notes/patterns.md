# Python 코딩테스트 패턴

Python 3.9와 표준 라이브러리만 사용한다.

## list

```python
numbers = [1, 2, 3]
squares = [x * x for x in numbers]
numbers.append(4)
last = numbers.pop()
```

## dict

```python
counts = {}
counts[key] = counts.get(key, 0) + 1
for key, value in counts.items():
    pass
```

## set

```python
seen = set(numbers)
seen.add(value)
exists = value in seen
```

## sort key / lambda

```python
items.sort(key=lambda x: (x[1], x[0]))
sorted_items = sorted(items, key=lambda x: -x[1])
```

## stack

```python
stack = []
stack.append(value)
value = stack.pop()
```

## queue / deque

```python
from collections import deque

queue = deque([start])
queue.append(next_value)
value = queue.popleft()
```

## Counter

```python
from collections import Counter

counts = Counter(numbers)
most_common = counts.most_common(1)
```

## defaultdict

```python
from collections import defaultdict

graph = defaultdict(list)
graph[a].append(b)
```

## heapq

```python
import heapq

heap = []
heapq.heappush(heap, value)
smallest = heapq.heappop(heap)
# 최대 힙: 값을 음수로 넣고 꺼낼 때 다시 부호 반전
```

## combinations / permutations

```python
from itertools import combinations, permutations

for pair in combinations(items, 2):
    pass
for order in permutations(items, 2):
    pass
```

## BFS 기본 구조

```python
from collections import deque

queue = deque([start])
visited = {start}
while queue:
    current = queue.popleft()
    for next_node in graph[current]:
        if next_node not in visited:
            visited.add(next_node)
            queue.append(next_node)
```

## DFS 기본 구조

```python
stack = [start]
visited = set()
while stack:
    current = stack.pop()
    if current in visited:
        continue
    visited.add(current)
    stack.extend(graph[current])
```

## 이분탐색 기본 구조

```python
left, right = 0, len(numbers) - 1
while left <= right:
    mid = (left + right) // 2
    if numbers[mid] < target:
        left = mid + 1
    elif numbers[mid] > target:
        right = mid - 1
    else:
        break
```

## 시간복잡도 체크리스트

- 입력 크기 `N`을 먼저 확인했는가?
- 반복문 중첩으로 `O(N^2)` 이상이 되지 않는가?
- list의 `in`, 중간 삽입/삭제는 `O(N)`임을 고려했는가?
- 빠른 조회가 필요하면 dict/set을 고려했는가?
- 정렬 `O(N log N)`으로 문제를 단순화할 수 있는가?
- BFS 큐는 list가 아니라 deque를 사용했는가?
- 완전탐색의 경우의 수를 실제로 계산했는가?

# dict
count[x] = count.get(x, 0) + 1

# set
seen = set()

# sort
sorted(arr, reverse = True)
arr.sort(key=lambda x: x[1])

# queue
from collections import deque
q = deque()
q.append(x)
q.popleft()

# heap
import heapq
heapq.heappush(heap, x)
heapq.heappop(heap)
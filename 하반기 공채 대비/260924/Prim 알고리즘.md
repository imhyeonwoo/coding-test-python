# [Prim - 최소 신장 트리(MST)]

## 목표:
모든 노드를 최소 비용으로 연결한다.

## 자료구조:
- graph: 인접 리스트
- heap: (간선 비용, 도착 노드)
- visited: MST에 포함된 노드인지

## 순서:
1. 시작 노드를 비용 0으로 힙에 삽입
2. 힙에서 비용이 가장 작은 후보를 꺼냄
3. 이미 방문한 노드면 continue
4. 새로운 노드면 visited=True, 비용 누적
5. 새로운 노드의 미방문 이웃을 힙에 추가
6. 모든 노드가 연결될 때까지 반복

## 핵심:
- 다익스트라와 달리 누적 거리를 힙에 넣지 않는다.
- 간선 하나의 비용으로 우선순위를 정한다.
- 방문 처리는 힙에서 꺼내 확정할 때 한다.
- 연결된 그래프라면 어떤 노드에서 시작해도 최소 총비용은 같다.

### 시간: O(V + E log E)
### 공간: O(V + E)

---

## 섬 연결하기 [[link](https://school.programmers.co.kr/learn/courses/30/lessons/42861?language=python3)]

```Python
import heapq as hq

def solution(n, costs):
    network = [[] for _ in range(n)]
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
        
    # 모든 노드 -> 통행 가능
    
    def find_shortest(graph, start):
        N = len(graph)
        heap = []
        visited = [False] * N   # 한 번 방문한 섬 안 지나가는게 최적 (그리디)
        distance = 0
        
        # start node
        hq.heappush(heap, (0, start))
        
        while heap:
            current_dist, current_node = hq.heappop(heap)
            
            if visited[current_node]:
                continue
            
            visited[current_node] = True
            distance += current_dist

            for next_node, cost in graph[current_node]:
                if not visited[next_node]:
                    hq.heappush(heap, (cost, next_node))

        return distance
    
    return find_shortest(network, 0)
```
# 나의 풀이 -> BFS로 풀이
from collections import deque

def solution(n, edge):
    adj_list = [[] for _ in range(n)]
    
    # graph representation
    for v1, v2 in edge:
        w1, w2 = v1-1, v2-1
        adj_list[w1].append(w2)
        adj_list[w2].append(w1)
    # print(adj_list)
    
    queue = deque([])
    visited = [False] * n
    
    # 1번 노드(인덱스 0) 방문 처리
    queue.append((0, 0))    # (node, distance)
    visited[0] = True
    distances = []
    distances.append(0)
    
    while queue:
        node, distance = queue.popleft()
        
        for next_node in adj_list[node]:
            if not visited[next_node]:
                visited[next_node] = True
                queue.append((next_node, distance + 1))
                distances.append(distance + 1)
    
    return distances.count(max(distances))


# Dijkstra 풀이
import heapq as hq
INF = float('inf')

def solution(n, edge):
    adj_list = [[] for _ in range(n)]
    
    for v1, v2 in edge:
        v1 -= 1
        v2 -= 1
        adj_list[v1].append((v2, 1))
        adj_list[v2].append((v1, 1))
    
    heap = []
    distance = [INF] * n
    
    # 시작노드 처리
    distance[0] = 0
    hq.heappush(heap, (0, 0))
    
    while heap:
        current_dist, node = hq.heappop(heap)
        
        # 이미 더 짧은 경로를 알고 있으면 무시
        if current_dist > distance[node]:
            continue
        
        # 현재 노드에서 갈 수 있는 이웃들을 보면서, 더 짧은 경로를 찾으면 최단거리를 갱신하고 heap에 넣기
        for next_node, cost in adj_list[node]:
            new_dist = current_dist + cost
            
            if new_dist < distance[next_node]:
                distance[next_node] = new_dist
                hq.heappush(heap, (new_dist, next_node))

    max_dist = max(distance)

    return distance.count(max_dist)
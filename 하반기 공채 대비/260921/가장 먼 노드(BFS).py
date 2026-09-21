from collections import deque

def solution(n, edge):
    graph = [[] for _ in range(n)]
    
    for v1, v2 in edge:
        v1 -= 1
        v2 -= 1
        graph[v1].append(v2)
        graph[v2].append(v1)
    # print(graph)
    
    start = 0
    queue = deque([])
    visited = [False] * n
    distance = [0] * n
    
    # 시작 노드 방문 처리
    queue.append(start)
    visited[start] = True
    distance[start] = 0
    
    while queue:
        current_node = queue.popleft()
        
        for next_node in graph[current_node]:
            if not visited[next_node]:
                visited[next_node] = True
                distance[next_node] = distance[current_node] + 1
                queue.append(next_node)
    
    # print(visited)
    # print(distance)
    
    return distance.count(max(distance))
'''
Dijkstra 풀이
'''
import heapq as hq
INF = float('inf')

def solution(n, edge):
    graph = [[] for _ in range(n)]  # (인접노드, 엣지 비용)
    
    for v1, v2 in edge:
        v1 -= 1
        v2 -= 1
        graph[v1].append((v2, 1))
        graph[v2].append((v1, 1))
    # print(graph)
    
    heap = []   # (누적거리, 노드)
    distance = [INF] * n
    
    start = 0
    
    hq.heappush(heap, (0, start))
    distance[start] = 0
    
    while heap:
        accumulated_dist, node = hq.heappop(heap)
        
        # 이미 더 짧은 경로라면 무시
        if distance[node] < accumulated_dist:
            continue
        
        # 현재 노드(node)와 인접한 노드(next_node) 관찰
        for next_node, cost in graph[node]:
            new_dist = accumulated_dist + cost
            
            if new_dist < distance[next_node]:
                distance[next_node] = new_dist
                hq.heappush(heap, (new_dist, next_node))
                
    return distance.count(max(distance))

'''
- distance[node]는 현재까지 발견한 최단거리
- accumulated_dist는 방금 힙에서 꺼낸 경로의 거리 
- 힙에서 꺼낸 거리가 더 길다면 이미 쓸모없는 기록이므로 continue로 건너뜀
'''
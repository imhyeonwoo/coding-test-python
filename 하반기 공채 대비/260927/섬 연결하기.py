import heapq as hq

def solution(n, costs):
    network = [[] for _ in range(n)]
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
        
    # 모든 섬이 어떻게든 연결되어있음
    # 시작노드 -> 미방문 인접 노드들 heap에 넣기
        # heap 중에 cost 최소를 거리에 더하기 -> 방문 확정
        
    heap = []
    visited = [False] * n
    
    start = 0
    hq.heappush(heap, (0, start))
    
    distance = 0
    
    while heap:
        cost, node = hq.heappop(heap)       # 최소 cost 노드
        
        if visited[node]:
            continue    # heap에서 꺼낸 간선의 도착점이 이미 MST에 들어가 있으면, 그 간선은 선택하지 않는다.
        
        distance += cost
        visited[node] = True
        
        for next_node, cost in network[node]:
            if not visited[next_node]:
                hq.heappush(heap, (cost, next_node))
                
    return distance
import heapq as hq

def solution(n, costs):
    network = [[] for _ in range(n)]
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
        
    '''
    - 연결할 수 없는 섬 없음
    - 시작 노드
        - 연결된 모든 노드와 거리 heap에 넣기
        - 그 중 최솟값을 거리에 -> 이때 방문 확정
    '''
    
    heap = []   # (cost, node)
    visited = [False] * n
    
    start = 0
    hq.heappush(heap, (0, start))
    distance = 0
    
    while heap:
        # print(heap, distance)
        cost, current_node = hq.heappop(heap)
        
        if visited[current_node]:
            continue
        
        distance += cost
        visited[current_node] = True
        
        for next_node, cost in network[current_node]:
            if not visited[next_node]:
                hq.heappush(heap, (cost, next_node))
    
    return distance
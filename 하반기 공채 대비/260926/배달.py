import heapq as hq
INF = float('inf')

def solution(N, road, K):
    network = [[] for _ in range(N)]
    
    for v1, v2, cost in road:
        v1 -= 1
        v2 -= 1
        network[v1].append((v2, cost))
        network[v2].append((v1, cost))
        
    heap = []   # (누적거리, 노드)
    distance = [INF] * N
    
    # 시작노드(0번 노드) 처리
    start = 0
    hq.heappush(heap, (0, start))
    distance[start] = 0
    
    while heap:
        accumulated_dist, current_node = hq.heappop(heap)
        
        if distance[current_node] < accumulated_dist:
            continue
            
        for next_node, cost in network[current_node]:
            new_dist = accumulated_dist + cost
            
            if new_dist < distance[next_node]:
                distance[next_node] = new_dist
                hq.heappush(heap, (new_dist, next_node))
    
    # print(distance)
    
    cnt = 0
    
    for dist in distance:
        if dist <= K:
            cnt += 1
    
    return cnt
import heapq as hq
INF = float('inf')

def solution(N, road, K):
    graph = [[] for _ in range(N)]
    
    for a, b, cost in road:
        a -= 1
        b -= 1
        graph[a].append((b, cost))
        graph[b].append((a, cost))
    # print(graph)
    
    heap = []
    distance = [INF] * N
    
    # 시작노드 처리
    start = 0
    distance[start] = 0
    hq.heappush(heap, (0, start))
    
    while heap:
        accumulated_dist, current_node = hq.heappop(heap)
        
        # if accumulated_dist < distance[current_node]:
        if accumulated_dist > distance[current_node]:
            continue
        
        for next_node, cost in graph[current_node]:
            new_dist = accumulated_dist + cost
            
            if new_dist < distance[next_node]:
                distance[next_node] = new_dist
                hq.heappush(heap, (new_dist, next_node))
                
    answer = 0
    
    for dist in distance:
        if dist <= K:
            answer += 1
    
    return answer
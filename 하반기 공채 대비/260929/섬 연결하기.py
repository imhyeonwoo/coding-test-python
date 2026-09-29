# https://school.programmers.co.kr/learn/courses/30/lessons/42861
import heapq as hq

def solution(n, costs):
    network = [[] for _ in range(n)]
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
        
    # 모든 섬은 연결되어 있음 -> MST 구하기
    visited = [False] * n
    heap = []
    total = 0
    
    start = 0
    hq.heappush(heap, (0, start))   # 시작점을 처리하기 위한 더미 데이터
    
    while heap:
        min_cost, current_node = hq.heappop(heap)
        
        if visited[current_node]:
            continue
        
        visited[current_node] = True
        total += min_cost
        
        for next_node, cost in network[current_node]:
            if not visited[next_node]:
                hq.heappush(heap, (cost, next_node))
    
    return total

'''
Prim 알고리즘
- 현재까지 연결한 섬들에서 갈 수 있는 가장 싼 다리를 계속 선택한다.
- visited = 이미 MST에 들어간 노드


- 별개로 Dijkstra는 heap에 (시작점부터 누적 거리, node)
'''
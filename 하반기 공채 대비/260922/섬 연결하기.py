# 초반에 접근 잘못한 풀이
import heapq as hq
INF = float('inf')

def solution(n, costs):
    '''
    Dijkstra -> 모든 노드에서 실행해보고 -> 거리합이 제일 작은거??
    '''
    network = [[] for _ in range(n)]    # (노드, 비용)
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
        
    def dijkstra(graph, start):
        N = len(graph)
        distance = [INF] * N    # 아직 안 가본 노드들은 거리 모두 INF

        heap = []   # (누적거리, 노드)

        # 시작 노드 처리
        hq.heappush(heap, (0, start))
        distance[start] = 0 # 시작노드의 누적거리는 0

        while heap:
            accumulated_dist, current_node = hq.heappop(heap)

            if distance[current_node] > accumulated_dist:
                continue

            for next_node, cost in graph[current_node]:
                new_dist = accumulated_dist + cost

                if new_dist < distance[next_node]:
                    distance[next_node] = new_dist
                    hq.heappush(heap, (new_dist, next_node))

        return distance
        
    for i in range(n):
        print(dijkstra(network, i))

# 2차 풀이 : 틀림
import heapq as hq
INF = float('inf')

def solution(n, costs):
    network = [[] for _ in range(n)]
    
    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))
    
    # 한 번 지나간 다리는 안 건너는게 이득이므로 visited 사용 ㄱㅊ을 듯
    def find_shortest(graph, start):
        N = len(graph)
        heap = []
        visited = [False] * N
        
        hq.heappush(heap, (0, start))
        distance = 0
        visited[start] = True
        
        while heap:
            current_dist, current_node = hq.heappop(heap)
            
            for next_node, cost in graph[current_node]:
                temp_dist = current_dist
                if not visited[next_node]:
                    visited[next_node] = True
                    temp_dist += cost
                    hq.heappush(heap, (temp_dist, next_node))
        
        # 방문 못하는 섬이 있는 경우
        for i in range(N):
            if not visited[i]:
                return INF
            
        return distance                
    
    # print(find_shortest(network, 0))


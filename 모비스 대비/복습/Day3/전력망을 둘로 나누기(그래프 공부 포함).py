# 인접 행렬 DFS
def count_group(arr, start):
    l = len(arr)
    visited = [False] * l
    
    stack = [start]
    visited[start] = True
    
    count = 0
    
    while stack:
        current = stack.pop()
        count += 1
        
        for neighbor in range(l):
            if arr[current][neighbor] == 1 and not visited[neighbor]:
                stack.append(neighbor)
                visited[neighbor] = 1
    return count

def print_matrix(arr):
    l = len(arr)
    for i in range(l):
        print(arr[i])
    
def solution(n, wires):
    state = [[0]*n for _ in range(n)]
    
    for wire in wires:
        v1, v2 = wire
        state[v1-1][v2-1] = 1
        state[v2-1][v1-1] = 1
    
    # print_matrix(state)
    
    temp = []
    
    for wire in wires:
        # 하나씩 끊어보기
        v1, v2 = wire
        state[v1-1][v2-1] = 0
        state[v2-1][v1-1] = 0
        
        # 두 전력망 차이 구하기 : v1-v2를 끊었으므로 둘은 무조건 다른 그룹
        group1 = count_group(state, v1-1)
        group2 = n - group1     # group2 = count_group(state, v2-1)
        
        temp.append(abs(group1 - group2))
        
        # 다시 복구
        state[v1-1][v2-1] = 1
        state[v2-1][v1-1] = 1
    
    return min(temp)


# 인접 리스트
def count_group(graph, start):
    visited = [False] * len(graph)
    stack = []
    
    # 현재 노드 방문 처리
    stack.append(start)
    visited[start] = True
    count = 0
    
    # 이웃 노드 탐색
    while stack:
        current = stack.pop()
        count += 1
        
        for next_node in graph[current]:
            if not visited[next_node]:
                stack.append(next_node)
                visited[next_node] = True
            
    return count

def solution(n, wires):
    graph = [[] for _ in range(n)]
    
    for v1, v2 in wires:
        graph[v1-1].append(v2-1)
        graph[v2-1].append(v1-1)
    
    temp = []
    
    for v1, v2 in wires:
        a = v1 - 1
        b = v2 - 1
        # 전선 끊기
        graph[a].remove(b)
        graph[b].remove(a)
        
        # 두 그룹의 차이 구하기
        group1 = count_group(graph, a)
        group2 = n - group1
        temp.append(abs(group1 - group2))
        
        # 복구
        graph[a].append(b)
        graph[b].append(a)
        
    return min(temp)
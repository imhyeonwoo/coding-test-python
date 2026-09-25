def solution(n, wires):
    network = [[] for _ in range(n)]
    
    for v1, v2 in wires:
        v1 -= 1
        v2 -= 1
        network[v1].append(v2)
        network[v2].append(v1)
    
    def calc_towers(graph, start):
        stack = []
        cnt = 1
        
        visited = [False] * n
        
        stack.append(start)
        visited[start] = True
        
        while stack:
            current_node = stack.pop()
            
            for next_node in graph[current_node]:
                if not visited[next_node]:
                    visited[next_node] = True
                    cnt += 1
                    stack.append(next_node)
        
        return cnt
    
    subs = []
    
    for v1, v2 in wires:
        v1 -= 1
        v2 -= 1
        
        # v1-v2 전선 끊기
        network[v1].remove(v2)
        network[v2].remove(v1)
        
        # v1 포함 connected components 개수 구하기
        num1 = calc_towers(network, v1)
        num2 = n - num1
        
        if num1 == num2:
            return 0
        
        subs.append(abs(num1 - num2))
        
        # 복구
        network[v1].append(v2)
        network[v2].append(v1)
        

    return min(subs)
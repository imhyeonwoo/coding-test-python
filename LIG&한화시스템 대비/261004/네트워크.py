def solution(n, computers):
    visited = [False] * n
    
    def connected_components(graph, start):
        stack = []
        cnt = 0
        
        stack.append(start)
        visited[start] = True
        cnt += 1
        
        while stack:
            current_node = stack.pop()
            
            for i in range(n):
                if graph[current_node][i] == 1 and not visited[i]:
                    visited[i] = True
                    cnt += 1
                    stack.append(i)
        
        return cnt
    
    answer = 0
    
    for i in range(n):
        if not visited[i]:
            if connected_components(computers, i):
                answer += 1
    
    return answer
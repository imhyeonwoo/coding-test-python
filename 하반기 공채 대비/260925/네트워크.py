def solution(n, computers):
    # computers 자체가 adjacency matrix
    
    visited = [False] * n
    
    def connected_components(adj_matrix, start):
        stack = []
        
        stack.append(start)
        visited[start] = True
        cnt = 1
        
        while stack:
            current_node = stack.pop()
            
            for i in range(n):
                if adj_matrix[current_node][i] == 1 and not visited[i]:
                    visited[i] = True
                    cnt += 1
                    # stack.append(current_node)        # 이거 아님!! -> 주의... 꼼꼼히!!
                    stack.append(i)
        
        return cnt
    
    answer = 0
    
    for i in range(n):
        if not visited[i]:
            if connected_components(computers, i) != 0:
                answer += 1
    
    return answer
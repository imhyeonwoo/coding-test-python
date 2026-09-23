'''
https://school.programmers.co.kr/learn/courses/30/lessons/86971
'''
# 풀이
def print_network(network):
    N = len(network)
    for i in range(N):
        for j in range(N):
            print(network[i][j], end = " ")
        print()
    print()
    
def count_group(network, start):
    N = len(network)
    visited = [False] * N
    stack = []
    
    stack.append(start)
    visited[start] = True
    
    count = 0
    while stack:
        current = stack.pop()
        count += 1
        
        for neighbor in range(N):
            if network[current][neighbor] == 1 and not visited[neighbor]:
                stack.append(neighbor)
                visited[neighbor] = True
    return count
        
def solution(n, wires):
    network = [[0] * n for _ in range(n)]   # adjacency matrix
    
    for i, j in wires:
        network[i-1][j-1] = network[j-1][i-1] = 1
    # print_network(network)
    
    temp = []
    for wire in wires:
        i, j = wire
        network[i-1][j-1] = network[j-1][i-1] = 0   # 삭제
        
        # 탑 i가 속한 그룹의 탑 개수
        group1 = count_group(network, i - 1)    # i번 탑의 인덱스는 i - 1
        # 나머지 그룹의 탑 개수
        group2 = n - group1
        temp.append(abs(group1 - group2))
        
        network[i-1][j-1] = network[j-1][i-1] = 1   # 복구
    
    return min(temp)
'''
stack이 하는 역할을 재귀 호출이 대신
'''
computers = [
    [1, 1, 0, 0],
    [1, 1, 0, 0],
    [0, 0, 1, 1],
    [0, 0, 1, 1]
]

n = len(computers)

def dfs(graph, current, visited):
    visited[current] = True

    for next_node in range(n):
        if graph[current][next_node] == 1 and not visited[next_node]:
            dfs(graph, next_node, visited)

visited = [False] * n

answer = 0

for i in range(n):
    if not visited[i]:
        dfs(computers, i, visited)
        answer += 1

print(answer)
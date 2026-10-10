from collections import deque

def solution(n, edge):
    network = [[] for _ in range(n)]

    # Graph Representation (Adjacency List)
    for a, b in edge:
        a -= 1
        b -= 1
        network[a].append(b)
        network[b].append(a)

    # BFS (start -> always node 0)
    start = 0
    visited = [False] * n
    distance = [0] * n

    queue = deque([start])
    visited[start] = True
    distance[start] = 0

    while queue:
        current_node = queue.popleft()

        for next_node in network[current_node]:
            if not visited[next_node]:
                visited[next_node] = True
                distance[next_node] = distance[current_node] + 1
                queue.append(next_node)

    return distance.count(max(distance))
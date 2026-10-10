def solution(n, wires):
    network = [[] for _ in range(n)]

    # Graph Representation (Adjacency List)
    for v1, v2 in wires:
        v1 -= 1
        v2 -= 1
        network[v1].append(v2)
        network[v2].append(v1)

    # Count Connected Towers
    def count_towers(graph, start):
        N = len(graph)
        visited = [False] * N

        stack = [start]
        visited[start] = True
        cnt = 1

        while stack:
            current_node = stack.pop()

            for next_node in graph[current_node]:
                if not visited[next_node]:
                    visited[next_node] = True
                    cnt += 1
                    stack.append(next_node)

        return cnt


    # Exhaustive Searh
    numbers = []

    for v1, v2 in wires:
        v1 -= 1
        v2 -= 1
        # Cut v1-v2 wire
        network[v1].remove(v2)
        network[v2].remove(v1)

        # Count Two Connected Components
        group1 = count_towers(network, v1)
        group2 = n - group1

        if group1 == group2:
            return 0
        else:
            numbers.append(abs(group1 - group2))

        # Repair v1-v2 wire
        network[v1].append(v2)
        network[v2].append(v1)

    return min(numbers)
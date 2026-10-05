import heapq as hq

def solution(n, costs):
    network = [[] for _ in range(n)]

    for i1, i2, cost in costs:
        network[i1].append((i2, cost))
        network[i2].append((i1, cost))

    heap = []
    visited = [False] * n

    # start node
    start = 0
    hq.heappush(heap, (0, start))

    total_dist = 0

    while heap:
        min_dist, node = hq.heappop(heap)

        if visited[node]:
            continue

        visited[node] = True
        total_dist += min_dist

        for next_node, cost in network[node]:
            if not visited[next_node]:
                hq.heappush(heap, (cost, next_node))

    return total_dist
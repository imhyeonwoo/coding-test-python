import heapq as hq
INF = float('inf')

def solution(N, road, K):
    network = [[] for _ in range(N)]

    # Graph Representation
    for a, b, cost in road:
        a -= 1
        b -= 1
        network[a].append((b, cost))
        network[b].append((a, cost))

    distance = [INF] * N
    heap = []

    # Dijkstra
    start = 0
    distance[start] = 0
    hq.heappush(heap, (0, start))

    while heap:
        accumulated_dist, current_node = hq.heappop(heap)

        if distance[current_node] < accumulated_dist:
            continue

        for next_node, cost in network[current_node]:
            new_dist = accumulated_dist + cost

            if new_dist < distance[next_node]:
                distance[next_node] = new_dist
                hq.heappush(heap, (new_dist, next_node))

    cnt = 0

    for dist in distance:
        if dist <= K:
            cnt += 1

    return cnt
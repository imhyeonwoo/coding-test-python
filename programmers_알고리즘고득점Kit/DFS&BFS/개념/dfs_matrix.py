def dfs(graph, v, visited):
    # 현재 노드 방문 처리
    visited[v] = True
    print(v, end = " ")

    # 1번 노드부터 마지막 노드까지
    for i in range(1, len(graph)):
        # 인접 and 미방문
        if graph[v][i] == 1 and not visited[i]:
            dfs(graph, i, visited)


def main():
    # Adjacency Matrix
    graph = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0],  # 0번은 사용하지 않음
        [0, 0, 1, 1, 0, 0, 0, 0, 1],  # 1번
        [0, 1, 0, 0, 0, 0, 0, 1, 0],  # 2번
        [0, 1, 0, 0, 1, 1, 0, 0, 0],  # 3번
        [0, 0, 0, 1, 0, 1, 0, 0, 0],  # 4번
        [0, 0, 0, 1, 1, 0, 0, 0, 0],  # 5번
        [0, 0, 0, 0, 0, 0, 0, 1, 0],  # 6번
        [0, 0, 1, 0, 0, 0, 1, 0, 1],  # 7번
        [0, 1, 0, 0, 0, 0, 0, 1, 0]   # 8번
    ]

    # 각 노드의 방문 정보가 담긴 1차원 리스트
    visited = [False] * 9

    # DFS 수행
    start = 1
    dfs(graph, start, visited)


if __name__ == "__main__":
    main()
def dfs(graph, v, visited):
    # 현재 노드 방문 처리
    visited[v] = True
    print(v, end = " ")

    # 현재 노드와 인접한 노드 재귀적으로
    for i in graph[v]:
        if not visited[i]:
            dfs(graph, i, visited)


def main():
    # Adjacency List (2차원 리스트)
    graph = [
        [],
        [2,3,8],
        [1,7],
        [1,4,5],
        [3,5],
        [3,4],
        [7],
        [2,6,8],
        [1,7]
    ]

    # 각 노드의 방문 정보가 담긴 1차원 리스트
    visited = [False] * 9

    # DFS 수행
    start = 1
    dfs(graph, start, visited)


if __name__ == "__main__":
    main()
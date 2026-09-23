from collections import deque

def bfs(graph, start, visited):
    queue = deque([start])
    visited[start] = True

    # Queue가 빌 때까지
    while queue:
        # 현재 처리할 노드 v
        v = queue.popleft()
        print(v, end = " ")
        # 인접한 모든 노드 처리
        for i in graph[v]:
            if not visited[i]:
                queue.append(i)
                visited[i] = True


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
    bfs(graph, start, visited)


if __name__ == "__main__":
    main()
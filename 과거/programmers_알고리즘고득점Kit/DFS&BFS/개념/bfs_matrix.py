from collections import deque

def bfs(graph, start, visited):
    queue = deque([start])
    visited[start] = True

    # Queue가 빌 때까지
    while queue:
        # 현재 처리할 노드 v
        v = queue.popleft()
        print(v, end = " ")
        # 모든 노드 확인
        for i in range(1, len(graph)):
            if graph[v][i] == 1 and not visited[i]:
                queue.append(i)
                visited[i] = True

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
    bfs(graph, start, visited)


if __name__ == "__main__":
    main()
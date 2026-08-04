'''
DFS 연습 문제 3 — 연결된 컴퓨터 개수

컴퓨터의 연결 상태가 2차원 배열 computers로 주어진다.
computers[i][j] == 1
이면 i번 컴퓨터와 j번 컴퓨터가 연결되어 있다는 뜻이다.

서로 직접 연결되어 있지 않아도 다른 컴퓨터를 통해 연결되어 있다면 같은 네트워크로 본다.

다음 연결 상태에서 네트워크의 개수를 구해라.
computers = [
    [1, 1, 0, 0],
    [1, 1, 0, 0],
    [0, 0, 1, 1],
    [0, 0, 1, 1]
]
반환값 : 2

연결 관계는 다음과 같다.
0번 ↔ 1번, 2번 ↔ 3번
따라서 네트워크는 총 2개다.
'''
# connected components 구하는 문제인 듯
computers = [
    [1, 1, 0, 0],
    [1, 1, 0, 0],
    [0, 0, 1, 1],
    [0, 0, 1, 1]
]

n = len(computers)

def dfs(graph, start, visited):
    stack = [start]
    visited[start] = True

    while stack:
        v = stack.pop()
        for i in range(n):
            if graph[v][i] == 1 and not visited[i]:
                stack.append(i)
                visited[i] = True

visited = [False] * n

answer = 0
for i in range(n):
    if not visited[i]:
        dfs(computers, i, visited)
        answer += 1

print(answer)
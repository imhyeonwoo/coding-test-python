'''
DFS 연습 문제 — 모든 순열 만들기

숫자 배열이 주어진다.
numbers = [1, 2, 3]
각 숫자를 정확히 한 번씩 사용해서 만들 수 있는 모든 순서를 출력해라.

출력 순서는 상관없다.

예시 출력:
[1, 2, 3]
[1, 3, 2]
[2, 1, 3]
[2, 3, 1]
[3, 1, 2]
[3, 2, 1]
'''
# 방문 처리를 되돌리는 백트래킹형 DFS
numbers = [1, 2, 3]
n = len(numbers)

visited = [False] * n

def dfs(path):
    if len(path) == n:
        print(path)
        return

    for i in range(n):
        if not visited[i]:
            visited[i] = True
            path.append(numbers[i])

            dfs(path)

            path.pop()
            visited[i] = False

dfs([])

'''
숫자 하나 고름
→ 그 상태로 더 깊이 감
→ 돌아오면 방금 고른 숫자를 취소함
'''
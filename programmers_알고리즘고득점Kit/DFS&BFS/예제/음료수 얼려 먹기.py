'''
https://github.com/imhyeonwoo/C-Algorithms/blob/main/Midterm%20Study/Lecture6_Recursion3_ConnectedComponentAnalysis/Lecture6_Recursion3_ConnectedComponentAnalysis/main.c
'''
def dfs(graph, x, y, visited):
    n, m = len(graph), len(graph[0])

    if x < 0 or x >= n or y < 0 or y >= m:
        return False
    
    if graph[x][y] == 0 and not visited[x][y]:
        visited[x][y] = True
        dfs(graph, x-1, y, visited)
        dfs(graph, x+1, y, visited)
        dfs(graph, x, y-1, visited)
        dfs(graph, x, y+1, visited)

        return True

    return False


def main():
    ice = [
        [0,0,1,1,0],
        [0,0,0,1,1],
        [1,1,1,1,1],
        [0,0,0,0,0]
    ]
    n, m = len(ice), len(ice[0])
    visited = [[False]*m for _ in range(n)]

    count = 0
    for i in range(n):
        for j in range(m):
            if dfs(ice, i, j, visited):
                count += 1
    print(count)

if __name__ == "__main__":
    main()
'''
DFS 연습 문제 1 — 계단 점수 만들기

정수 n이 주어집니다.
현재 위치는 0이며, 한 번에 다음 두 가지 중 하나를 선택해서 이동할 수 있습니다.

1칸 이동
2칸 이동

정확히 n번째 칸에 도착하는 방법의 수를 반환하는 solution 함수를 작성하세요.
단, n번째 칸을 넘어가는 이동은 허용하지 않습니다.

제한사항
1 ≤ n ≤ 10
입출력 예
n = 4
return 5

4번째 칸에 도착하는 방법은 다음 5가지입니다.
1 → 1 → 1 → 1
1 → 1 → 2
1 → 2 → 1
2 → 1 → 1
2 → 2
'''
n = 4

def dfs(position):      # dfs(position)은 현재 position에서 시작해서 n에 도착하는 방법의 수를 반환
    if position == n:
        return 1

    if position > n:
        return 0
    
    return dfs(position + 1) + dfs(position + 2)
    # 현재 위치에서 출발해 목표에 도달하는 전체 방법 수는, 1칸 간 상태에서의 방법 수와 2칸 간 상태에서의 방법 수를 합한 것이다.

start = 0
print(dfs(start))
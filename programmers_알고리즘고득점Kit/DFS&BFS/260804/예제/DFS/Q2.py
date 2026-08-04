'''
DFS 연습 문제 2 — 숫자 선택해서 목표 합 만들기

정수 배열 numbers와 정수 target이 주어집니다.

각 숫자는 사용하거나 사용하지 않을 수 있습니다.
숫자의 순서는 바꾸지 않으며, 각 숫자는 최대 한 번만 사용할 수 있습니다.
'''
numbers = [1, 2, 3, 4]
target = 5

def dfs(count, total):          # 현재 몇 번째 숫자를 결정할 차례인지, 총합
    if count == len(numbers):
        if total == target:
            return 1
        else:
            return 0

    use_case = dfs(count + 1, total + numbers[count])  # 숫자를 사용하는 경우
    nonuse_case = dfs(count + 1, total + 0)             # 숫자를 사용하지 않는 경우

    return use_case + nonuse_case

print(dfs(0, 0))
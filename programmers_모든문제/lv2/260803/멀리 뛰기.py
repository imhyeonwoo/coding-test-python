'''
https://school.programmers.co.kr/learn/courses/30/lessons/12914
'''
'''
점화식 & DP(Dynamic Programming)
1. 초기값
2. 이전 값으로 현재 값을 구하는 관계

"크기가 n인 문제를 더 작은 문제로 나눌 수 있는가?"
'''
def solution(n):
    if n == 1:
        return 1

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = (dp[i - 1] + dp[i - 2]) % 1234567

    return dp[n]
def solution(n):
    if n == 1:
        return 1
    
    dp = [0] * (n+1)
    
    dp[0] = 1
    dp[1] = 1
    dp[2] = dp[0] + dp[1]
    
    # dp[i] : i번째 칸으로 오는 방법의 수
    # i-1 -> i 오는 방법의 수 : dp[i-1]
    # i-1 -> i 오는 방법의 수 : dp[i-2]
    
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2]
        dp[i] %= 1234567
        
    return dp[n]
def solution(n, times):
    # mid분동안 몇 명까지 처리 가능한지
    def can(mid):
        cnt = 0
        
        for time in times:
            cnt += mid // time
        
        return cnt >= n
    
    # 이분탐색
    left = 1
    right = max(times) * n      # 최악의 경우 : 제일 오래 걸리는 애가 n명 모두 처리
    
    while left <= right:
        mid = (left + right) // 2
        
        if can(mid):
            right = mid - 1
        else:
            left = mid + 1
            
    return left
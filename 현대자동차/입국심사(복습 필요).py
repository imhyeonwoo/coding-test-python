def solution(n, times):
    def can(t):     # t 시간동안 n명 처리 가능?
        cnt = 0

        for time in times:
            cnt += t // time

        return cnt >= n

    # 이분탐색
    left = 1
    right = max(times) * n      # 최악의 경우 : 제일 오래 걸리는 사람이 n명 처리

    while left <= right:
        mid = (left + right) // 2

        if can(mid):
            right = mid - 1
        else:
            left = mid + 1

    return left
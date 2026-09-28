def solution(diffs, times, limit):
    
    def can(level):
        total = 0
        
        for i in range(len(diffs)):
            diff = diffs[i]
            time_cur = times[i]
            
            if diff <= level:
                total += time_cur
            else:
                time_prev = times[i-1]  # i=0인 경우에는 diff==1, level >=1이므로 여기 올 일 없으므로 안전
                total += ((diff-level) * (time_cur+time_prev) + time_cur)
            
        return total <= limit
    
    left = 1
    right = max(diffs)

    while left < right:
        mid = (left + right) // 2

        if can(mid):
            right = mid
        else:
            left = mid + 1

    return left
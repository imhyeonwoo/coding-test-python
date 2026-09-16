'''
https://school.programmers.co.kr/learn/courses/30/lessons/176962
'''
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(plans):
    stack = []
    result = []
    
    # plans 안에 시간순 아닐 수 있으므로 정렬
    plans.sort(key=lambda x: to_minute(x[1]))
    
    for i in range(len(plans)-1):
        name, start, playtime = plans[i]
        next_name, next_start, next_playtime = plans[i+1]
        
        start = to_minute(start)
        next_start = to_minute(next_start)
        playtime = int(playtime)
        # next_playtime = int(next_playtime)
        
        available = next_start - start  # playtime이 이것보다 큰지 작은지 보면됨
        
        if playtime > available:    # 끝나기 전에 다음 과제 -> 잔여시간 : playtime - available
            stack.append((name, playtime - available))
        else:                       # 과제 끝내서 다음 과제 살펴보기
            result.append(name)     # 일단 끝난 과제 정답에 넣기
            
            # 다음 과제 가기 전까지 남은 시간동안 남은 과제들 있고, 남은 과제 할 시간 있는지 보기
            # <=> stack 안에 뭐가 있고, remain_time > 0
            remain_time = available - playtime
            
            while stack and remain_time > 0:
                # 남은 과제
                notyet_name, notyet_time = stack.pop()
                
                if notyet_time <= remain_time:   # 남은 과제할 시간 있음
                    result.append(notyet_name)
                    remain_time -= notyet_time
                else:                           # 남은 과제 모두 끝낼 시간 없으면 다시 stack에
                    stack.append((notyet_name, notyet_time - remain_time))
                    remain_time = 0     # 남은 시간 다 사용했으므로
                    
    # 마지막 과제 수행하기
    result.append(plans[-1][0])
    # print(result)
    # print(stack)
    
    while stack:
        left = stack.pop()
        result.append(left[0])
    
    return result
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60 * hour + minute

def solution(plans):
    # 멈춘 과제 -> LIFO -> stack으로 구현
    
    plans.sort(key = lambda x: x[1])    # 시작시간 오름차순
    
    stack = []  # 잠시 멈춘 과제
    result = []
    
    for i in range(len(plans) - 1):
        # 다음 과제 시작시간 알아야함 -> range(len(plans)-1)까지만 하고 맨 마지막 과제는 뒤에서 따로 처리
        current_name, current_start, current_playtime = plans[i]
        next_name, next_start, next_playtime = plans[i+1]
        
        current_start, next_start = to_minute(current_start), to_minute(next_start)
        current_playtime, next_playtime = int(current_playtime), int(next_playtime)
        
        # 현재 과제 시작시간 ~ 다음 과제 시작시간 간격
        interval = next_start - current_start
        
        if current_playtime > interval:
            stack.append((current_name, current_playtime-interval)) # (과제, 남은시간)
        
        else:
            result.append(current_name)
            left_time = interval - current_playtime
            
            # 이때 남은시간만큼 잠시 멈춘 과제 해줘야함
            while stack and left_time > 0:
                recent_name, recent_left = stack.pop()
                
                if recent_left <= left_time:
                    result.append(recent_name)
                    left_time -= recent_left
                else:
                    stack.append((recent_name, recent_left-left_time))
                    left_time = 0
    
    # 마지막 과제
    result.append(plans[len(plans)-1][0])
    
    while stack:
        name, _ = stack.pop()
        result.append(name)
    
    return result
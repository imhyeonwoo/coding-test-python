# 틀린 풀이 -> 조건 잘 잡기
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(plans):
    # 시작시간 순으로 정렬 (plans 길이 최대 1000)
    plans.sort(key = lambda x:x[1])
    print(plans)
# ['music', '12:20', '40'], ['computer', '12:30', '100'], ['science', '12:40', '50'], ['history', '14:00', '30']
    
    # 일시중지 과제
    stack = []  # 가장 최근에 멈춘 과제부터 시작 -> LIFO
    finished = []
    
    for i in range(len(plans)-1):
        name, start, playtime = plans[i]
        next_name, next_start, next_playtime = plans[i+1]
        
        start, next_start = to_minute(start), to_minute(next_start)
        playtime, next_playtime = int(playtime), int(next_playtime)
        
        # 현재 과목 데드라인
        deadline = next_start - start
        
        if playtime > deadline:
            stack.append((name, playtime - deadline))   # (과목, 남은시간)
        else:   # deadline 오기 전에 playtime 끝남 -> 남은 시간=deadline-playtime -> 이 시간동안 남은 과제 하기!
            finished.append(name)   # 일단 추가해주고
            
            left_time = deadline - playtime
            
            # while stack:    # 남은 과제 있으면 남은 시간동안 최대한 해주기
            #     recent_name, recent_time = stack[-1]
            #     if recent_time <= left_time:
            #         stack.pop()
            #         finished.append(recent_name)
            #     else:
            #         recent_time -= left_time
            #         stack.append((name, recent_time))   # 남은 시간동안 못했으니 다시 넣기
    return finished

'''
https://school.programmers.co.kr/learn/courses/30/lessons/176962
'''

# 수정된 풀이
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(plans):
    # 시작시간 순으로 정렬 (plans 길이 최대 1000)
    plans.sort(key = lambda x:x[1])
    # print(plans)
    
    # 일시중지 과제
    stack = []  # 가장 최근에 멈춘 과제부터 시작 -> LIFO -> stack
    finished = []
    
    for i in range(len(plans)-1):
        name, start, playtime = plans[i]
        next_name, next_start, next_playtime = plans[i+1]
        
        start, next_start = to_minute(start), to_minute(next_start)
        playtime, next_playtime = int(playtime), int(next_playtime)
        
        # 현재 과목 데드라인
        deadline = next_start - start
        
        if playtime > deadline:
            stack.append((name, playtime - deadline))   # (과목, 남은시간)
        else:   # deadline 오기 전에 playtime 끝남 -> 남은 시간=deadline-playtime -> 이 시간동안 남은 과제 하기!
            finished.append(name)   # 일단 추가해주고
            
            left_time = deadline - playtime
            
            while stack and left_time > 0:  # 남은 과제 있고 (있다면 시간 남아있는동안 최대한 처리해주기)
                recent_name, recent_time = stack.pop()
                
                if recent_time <= left_time:
                    finished.append(recent_name)
                    left_time -= recent_time
                else:
                    stack.append((recent_name, recent_time-left_time))
                    left_time = 0
    
    # 맨 마지막 과제 해주기
    finished.append(plans[-1][0])
    # print(stack)
    # print(finished)
    # 맨 마지막 과제 했는데도 남은 과제 있으면? <=> stack not empty
    while stack:
        top = stack.pop()
        finished.append(top[0])
    
    return finished
'''

맞췄지만 변수명 정리 + 더 Pythonic하게
'''
# 내 풀이
def solution(schedules, timelogs, startday):
    answer = 0
    for i, timelog in enumerate(timelogs):
        ok = 0
        set_hour, set_min = schedules[i] // 100, schedules[i] % 100 + 10
        if set_min >= 60:
            set_hour += 1
            set_min -= 60
        set_time = 100*set_hour + set_min
        # print(set_time)
        
        timelog = timelog[(7-startday+1)%7:] + timelog[:(7-startday+1)%7]
        for day, time in enumerate(timelog, start = 1):
            if day < 6:
                if time <= set_time:
                    ok += 1
                    
        if ok == 5:
            answer += 1
    return answer

# 개선 코드
def solution(schedules, timelogs, startday):
    answer = 0
    rotation = (8 - startday) % 7

    for i, timelog in enumerate(timelogs):
        set_hour = schedules[i] // 100
        set_min = schedules[i] % 100 + 10

        if set_min >= 60:
            set_hour += 1
            set_min -= 60

        deadline = set_hour * 100 + set_min

        rotated_timelog = (
            timelog[rotation:] + timelog[:rotation]
        )

        on_time_count = 0

        for time in rotated_timelog[:5]:
            if time <= deadline:
                on_time_count += 1

        if on_time_count == 5:
            answer += 1

    return answer
'''
1. 회전값을 한 번만 계산
rotation = (8 - startday) % 7

2. 원본 출근 기록과 회전된 기록을 구분
rotated_timelog = timelog[rotation:] + timelog[:rotation]

3. 평일만 직접 순회
for time in rotated_timelog[:5]:
-> enumerate()와 day < 6 조건을 제거

4. 변수명 변경
set_time → deadline
ok → on_time_count
'''

# 더 간단하게 줄이는 선택적 표현
    # 평일 중 한 번이라도 늦으면 상품 대상이 아니므로 all()을 사용
def solution(schedules, timelogs, startday):
    answer = 0
    rotation = (8 - startday) % 7

    for schedule, timelog in zip(schedules, timelogs):
        hour = schedule // 100
        minute = schedule % 100 + 10

        if minute >= 60:
            hour += 1
            minute -= 60

        deadline = hour * 100 + minute
        rotated = timelog[rotation:] + timelog[:rotation]

        if all(time <= deadline for time in rotated[:5]):
            answer += 1

    return answer
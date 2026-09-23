'''
https://school.programmers.co.kr/learn/courses/30/lessons/468371
아이디어는 맞추긴 했는데...
- 리스트 연장(?)에서 좀 헤맴
- 최소공배수는 math.lcm
'''
# 내 풀이
import math

def solution(signals):
    n = len(signals)
    traffic_lights = []
    
    for signal in signals:
        traffic_light = []
        i = 1
        for light in signal:
            for _ in range(light):
                traffic_light.append(i)
            i += 1
        traffic_lights.append(traffic_light)
    print(traffic_lights)
    
    periods = [len(light) for light in traffic_lights]
    print(periods)
    lcm = math.lcm(*periods)
    print(lcm)
    
    for i, light in enumerate(traffic_lights):
        repeat = lcm // len(light)
        traffic_lights[i] = light * repeat
        
    for time in range(lcm):
        if all(traffic_lights[x][time] == 2 for x in range(n)):
            return time + 1
    
    return -1

# 개선 코드
import math

def solution(signals):
    traffic_lights = []

    for signal in signals:
        traffic_light = []
        state = 1

        for duration in signal:
            for _ in range(duration):
                traffic_light.append(state)
            state += 1

        traffic_lights.append(traffic_light)

    periods = [len(traffic_light) for traffic_light in traffic_lights]
    lcm = math.lcm(*periods)

    for i, traffic_light in enumerate(traffic_lights):
        repeat = lcm // len(traffic_light)
        traffic_lights[i] = traffic_light * repeat

    for time in range(lcm):
        if all(traffic_light[time] == 2 for traffic_light in traffic_lights):
            return time + 1

    return -1


# 최종 개선 코드 : 비효율적이게 리스트를 늘리지 않음
import math

def solution(signals):
    traffic_lights = []

    for signal in signals:
        traffic_light = []
        state = 1

        for duration in signal:
            traffic_light.extend([state] * duration)
            state += 1

        traffic_lights.append(traffic_light)

    periods = [len(light) for light in traffic_lights]
    lcm = math.lcm(*periods)

    for time in range(lcm):
        if all(
            light[time % len(light)] == 2
            for light in traffic_lights
        ):
            return time + 1

    return -1
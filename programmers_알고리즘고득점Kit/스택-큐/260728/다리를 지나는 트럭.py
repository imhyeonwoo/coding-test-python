'''
https://school.programmers.co.kr/learn/courses/30/lessons/42583
'''
from collections import deque

def solution(bridge_length, weight, truck_weights):
    # bridge_length: 다리 길이
    # weight: 다리가 견딜 수 있는 최대 무게
    # truck_weights: 트럭이 출발해야 하는 순서

    time = 0
    truck_weights = deque(truck_weights)

    # 다리의 각 위치를 표현
    on_bridge = deque([0] * bridge_length)

    # 현재 다리 위 트럭들의 총 무게
    current_weight = 0

    # 대기 트럭이 있거나 다리 위에 트럭이 남아 있는 동안 반복
    while truck_weights or current_weight > 0:
        time += 1

        # 다리 맨 앞의 트럭이 다리를 빠져나감
        out_truck = on_bridge.popleft()
        current_weight -= out_truck

        # 대기 중인 트럭이 있는 경우
        if truck_weights:
            next_truck = truck_weights[0]

            # 다음 트럭이 다리에 올라갈 수 있는 경우
            if current_weight + next_truck <= weight:
                next_truck = truck_weights.popleft()
                on_bridge.append(next_truck)
                current_weight += next_truck
            else:
                # 트럭이 올라갈 수 없으면 빈칸 추가
                on_bridge.append(0)
        else:
            # 대기 트럭이 없어도 다리 위 트럭을 이동시켜야 함
            on_bridge.append(0)

    return time
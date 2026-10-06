def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(plans):
    plans.sort(key = lambda x: x[1])

    result = []

    # 잠시 멈춘 과제 -> LIFO -> stack
    stack = []

    # 현재 과제랑 다음 과제 비교하기
    for i in range(len(plans) - 1):     # 마지막 과제 따로 처리해주기
        current_name, current_start, current_playtime = plans[i]
        _, next_start, _ = plans[i+1]

        current_start, next_start = to_minute(current_start), to_minute(next_start)
        current_playtime = int(current_playtime)

        available = next_start - current_start

        # 다음 과제 하기 전에 현재 과제 끝낼 수 없음
        if available < current_playtime:
            stack.append((current_name, current_playtime-available))
        else:
            result.append(current_name)
            left = available - current_playtime

            # left > 0인 동안 남은 과제 해주기
            while stack and left > 0:
                name, time = stack.pop()

                if left < time:
                    time -= left
                    stack.append((name, time))
                    left = 0
                else:
                    result.append(name)
                    left -= time

    # 맨 마지막 과제하기 -> 남은 과제 있다면 top부터 꺼내주기
    result.append(plans[-1][0])

    while stack:
        name, _ = stack.pop()
        result.append(name)

    return result
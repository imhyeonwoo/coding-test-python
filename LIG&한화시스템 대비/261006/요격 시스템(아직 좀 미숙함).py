EPSILON = 1e-9

def solution(targets):
    targets.sort(key = lambda x: x[1])

    cnt = 1

    # 시작 미사일
    missile = targets[0][1] - EPSILON

    for s, e in targets:
        if s < missile:
            continue
        else:
            cnt += 1
            missile = e - EPSILON

    return cnt
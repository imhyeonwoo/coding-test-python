def solution(progresses, speeds):
    lefts = []

    for progress, speed in zip(progresses, speeds):
        temp = 0
        while progress + speed * temp < 100:
            temp += 1
        lefts.append(temp)

    answer = []
    i = 0           # 시작 기준점

    while i < len(lefts):
        current = lefts[i]  # 비교 기준
        cnt = 1

        i += 1      # 한 칸 이동

        while i < len(lefts) and lefts[i] <= current:
            cnt += 1
            i += 1

        answer.append(cnt)

    return answer
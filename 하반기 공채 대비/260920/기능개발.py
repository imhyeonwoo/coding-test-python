'''
https://school.programmers.co.kr/learn/courses/30/lessons/42586
'''
def solution(progresses, speeds):
    remains = []

    # 1. 기능별 완료 일수 계산
    for progress, speed in zip(progresses, speeds):
        day = 0

        while progress + speed * day < 100:
            day += 1

        remains.append(day)

    # 2. 배포 묶음 처리
    answer = []

    deploy_day = remains[0]  # 현재 묶음의 배포 기준일
    count = 1                # 현재 묶음에 포함된 기능 수

    for day in remains[1:]:

        if day <= deploy_day:
            count += 1

        else:
            answer.append(count)  # 기존 묶음 저장
            deploy_day = day      # 새로운 기준일 설정
            count = 1             # 새로운 묶음 시작

    # 3. 마지막 묶음 저장
    answer.append(count)

    return answer
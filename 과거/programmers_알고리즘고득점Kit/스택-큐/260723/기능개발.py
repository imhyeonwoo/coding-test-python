'''
https://school.programmers.co.kr/learn/courses/30/lessons/42586
못 풂
'''
# 잘한 점 : 남은 날 계산하기
def solution(progresses, speeds):
    d_days = []     # 각 기능 별로 몇 일 후에 끝나는지 담기
    
    for progress, speed in zip(progresses, speeds):
        n = 0
        while progress + speed * n < 100:
            n += 1
        d_days.append(n)
    print(f"남은 날 : {d_days}")

# 풀이
''' 맨 앞 기능이 배포 가능할 때, 뒤에서 연속으로 완료된 기능까지 같이 꺼낸다. '''
from collections import deque

def solution(progresses, speeds):
    queue = deque()

    # 각 기능의 완료까지 필요한 일수 계산
    for progress, speed in zip(progresses, speeds):
        day = 0

        while progress + speed * day < 100:
            day += 1

        queue.append(day)

    answer = []

    while queue:
        # 현재 맨 앞 기능이 배포되는 날짜
        deploy_day = queue[0]
        count = 0

        # 해당 날짜까지 완료된 앞쪽 기능들을 연속해서 배포
        while queue and queue[0] <= deploy_day:
            queue.popleft()
            count += 1

        answer.append(count)

    return answer
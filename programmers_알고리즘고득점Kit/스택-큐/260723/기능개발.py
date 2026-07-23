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

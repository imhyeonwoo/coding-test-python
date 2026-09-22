'''
연속된 원소를 그룹으로 묶는 문제에서는 while로 인덱스를 직접 관리할 수 있다.

i를 증가시키면 이미 처리한 원소를 건너뛸 수 있으므로 visited가 필요 없을 수 있다.

단, 인덱스를 증가시키기 전에 범위 검사(i < N)를 하고, 처리해야 할 원소까지 실수로 건너뛰지 않는지 확인한다.
'''
def solution(progresses, speeds):
    d_days = []
    
    for progress, speed in zip(progresses, speeds):
        day = 0
        while progress + speed * day < 100:
            day += 1
        d_days.append(day)
    
    # print(d_days)
    
    N = len(d_days)
    visited = [False] * N
    answer = []
    
    for i in range(N):
        current = d_days[i]
        count = 0

        while i < N and current >= d_days[i] and not visited[i]:
            count += 1
            visited[i] = True
            i += 1
            
        if count != 0:
            answer.append(count)
            
    return answer
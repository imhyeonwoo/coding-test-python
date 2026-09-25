def solution(progresses, speeds):
    remains = []
    
    for progress, speed in zip(progresses, speeds):
        day = 0
        
        while progress + speed * day < 100:
            day += 1
        
        remains.append(day)
    
    # print(remains)
    
    N = len(remains)
    answer = []
    
    i = 0
    
    while i < N:
        current = remains[i]
        count = 0
        
        while i < N and remains[i] <= current:
            count += 1
            i += 1
        
        answer.append(count)
    
    return answer
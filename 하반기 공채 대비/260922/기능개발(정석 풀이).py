def solution(progresses, speeds):
    lefts = []
    
    for progress, speed in zip(progresses, speeds):
        temp = 0
        while progress + speed*temp < 100:
            temp += 1
        lefts.append(temp)
        
    # print(lefts)
    
    answer = []
    i = 0
    
    while i < len(lefts):
        current = lefts[i]
        cnt = 1
        
        i += 1
        
        while i < len(lefts) and lefts[i] <= current:
            cnt += 1
            i += 1
            
        answer.append(cnt)
    
    # print(answer)
    return answer
import math

def solution(n, w, num):
    top = math.ceil(n / w) - 1
    i = 0
    
    floor = 0
    for i in range(top+1):
        if i*w + 1 <= num <= i*w + w:
            floor = i
            break
    
    location = 0
    if floor % 2 == 1:
        for l in range(w, 0, -1):
            if floor*w + l == num:
                location = w-l
                break
    
    else:
        for l in range(1, w+1):
            if floor*w + l == num:
                location = l-1
                break
    
    cnt = 1     # 자기 자신 포함
    
    for f in range(floor+1, top+1):
        if f % 2 == 1:
            above_box = f*w + (w-location)
        else:
            above_box = f*w + location + 1
        
        if above_box <= n:
            cnt += 1
    
    return cnt
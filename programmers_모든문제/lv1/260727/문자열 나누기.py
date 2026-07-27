'''
https://school.programmers.co.kr/learn/courses/30/lessons/140108
애매하게 맞춤...
    - 동률이 안 되고 문자열이 끝날 수 있음 주의!!
'''
from collections import deque

def solution(s):
    qs = deque(s)
    answer = 0
    while qs:
        same = 0
        diff = 0
        x = qs[0]
        # print(qs)
        
        for i in range(len(qs)):
            if qs[i] != x:
                diff += 1
            else:
                same += 1
            
            if same == diff:
                break
                    
        for _ in range(same + diff):
            qs.popleft()
        answer += 1
    return answer
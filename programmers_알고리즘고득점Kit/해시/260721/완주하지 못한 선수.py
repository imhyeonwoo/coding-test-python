'''
https://school.programmers.co.kr/learn/courses/30/lessons/42576
'''
# 틀린 나의 답 : 75.0 / 100.0
from collections import Counter

def solution(participant, completion):
    count = Counter(participant)
    
    if len(set(participant) - set(completion)) != 0:
        return list(set(participant) - set(completion))[0]
    else:
        for name, cnt in count.items():
            if cnt != 1:
                return name


# 수정된 답 : 두 번 이상 등장한 사람이 반드시 미완주자라는 보장은 없습니다.
# 풀이 1
from collections import Counter

def solution(participant, completion):
    participant_count = Counter(participant)
    completion_count = Counter(completion)

    for name, cnt in participant_count.items():
        if cnt > completion_count[name]:
            return name
        
# 풀이 2
from collections import Counter

def solution(participant, completion):
    count = Counter(participant) - Counter(completion)
    return list(count.keys())[0]
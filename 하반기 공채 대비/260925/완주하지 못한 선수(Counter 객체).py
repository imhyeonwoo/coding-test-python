from collections import Counter

def solution(participant, completion):
    pc = Counter(participant)
    cc = Counter(completion)
    
#     print(pc)
#     print(cc)
    
#     print(pc - cc)
    
    result = pc - cc
    
    for ch in result.keys():
        return ch
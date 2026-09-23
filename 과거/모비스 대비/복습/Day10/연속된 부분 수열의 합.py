#https://school.programmers.co.kr/learn/courses/30/lessons/178870

def solution(sequence, k):
    left = 0
    possibles = []
    current_sum = 0
    
    for right in range(len(sequence)):
        current_sum += sequence[right]
        
        while current_sum > k:
            current_sum -= sequence[left]
            left += 1
            
        if current_sum == k:
            possibles.append([left, right])
    
    print(possibles)
    if len(possibles) == 1:
        return possibles[0]
    
    length = []
    
    for possible in possibles:
        start, last = possible
        length.append(last-start)
        
    shortest_idx = length.index(min(length))
    return possibles[shortest_idx]
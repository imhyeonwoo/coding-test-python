def solution(sequence, k):
    left = 0
    current_sum = 0
    possibles = []
    
    for right in range(len(sequence)):
        current_sum += sequence[right]
        
        while current_sum > k:
            current_sum -= sequence[left]
            left += 1
        
        if current_sum == k:
            possibles.append([left, right])
    
    if len(possibles) == 1:
        return possibles[0]
    
    length = []
    
    for l, r in possibles:
        length.append(r - l)
    
    shortest_idx = length.index(min(length))
    
    return possibles[shortest_idx]
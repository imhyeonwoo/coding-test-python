# https://school.programmers.co.kr/learn/courses/30/lessons/178870

def solution(sequence, k):
    possibles = []
    
    left = 0    # 부분수열에서 제일 작은 인덱스
    
    current_sum = 0
    
    for right in range(len(sequence)):  # right : 부분수열에서 제일 큰 인덱스
        
        current_sum += sequence[right]
        
        while current_sum > k:      # right는 오른쪽으로만 이동하고, 합이 너무 크면 left를 이동시켜 합을 줄임
            current_sum -= sequence[left]
            left += 1
            
        if current_sum == k:
            possibles.append([left, right])
            
    if len(possibles) == 1:
        return possibles[0]
    
    length = []
    
    for l, r in possibles:
        length.append(r - l)
        
    return possibles[length.index(min(length))]
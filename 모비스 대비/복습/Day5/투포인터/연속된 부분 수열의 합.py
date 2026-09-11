'''
https://school.programmers.co.kr/learn/courses/30/lessons/178870
'''
def solution(sequence, k):
    left = 0
    current = 0
    possibles = []
    
    for right in range(len(sequence)):
        current += sequence[right]
        
        while current > k:
            current -= sequence[left]
            left += 1
        
        if current == k:
            possibles.append([left, right])
    
    # print(possibles)
    
    if len(possibles) == 1:
        return possibles[0]
    
    length = []
    for possible in possibles:
        length.append(possible[1] - possible[0])
    
    # print(length)
    # print(length.index(min(length)))
    
    return possibles[length.index(min(length))]


'''
- 길이 구한거 잘했음
- 그런데 어차피 비내림차순 리스트라 길이 같은거 있어도 length.index(min(length))만으로 마지막 조건까지 커버 가능함!!

- 중요한건 투포인터 + 슬라이딩 윈도우
'''
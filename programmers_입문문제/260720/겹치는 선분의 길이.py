'''
선분 3개가 평행하게 놓여 있습니다. 
세 선분의 시작과 끝 좌표가 [[start, end], [start, end], [start, end]] 형태로 들어있는 2차원 배열 lines가 매개변수로 주어질 때,
두 개 이상의 선분이 겹치는 부분의 길이를 return 하도록 solution 함수를 완성해보세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120876
'''
# 틀린 나의 풀이
def solution(lines):
    answer = 0
    set1, set2, set3 = set(), set(), set()
    
    range1 = [*lines[0]] + [*lines[1]]
    range2 = [*lines[0]] + [*lines[2]]
    range3 = [*lines[1]] + [*lines[2]]
    
    if range1[1] > range1[2]:
        set1 |= {range1[2], range1[1]}
    if range2[1] > range2[2]:
        set2 |= {range2[2], range2[1]}
    if range3[1] > range3[2]:
        set3 |= {range3[2], range3[1]}
    answer_list = list(set1 | set2 | set3)
    for i in range(len(answer_list) - 1):
        answer += answer_list[i+1] - answer_list[i]
    return answer

# 수정된 풀이
def solution(lines):
    line1 = set(range(lines[0][0], lines[0][1]))
    line2 = set(range(lines[1][0], lines[1][1]))
    line3 = set(range(lines[2][0], lines[2][1]))
    
    overlap1 = line1 & line2
    overlap2 = line1 & line3
    overlap3 = line2 & line3
    
    overlap = overlap1 | overlap2 | overlap3
    
    return len(overlap)
'''
https://school.programmers.co.kr/learn/courses/30/lessons/161989
'''
# 아이디어는 괜찮았는데 구현 실해
def solution(n, m, section):
    '''   
    1 2 3 4 5 6 7 8 9 10
    m = 4
    section : [1, 5, 10]
    1부터 m개 페인트 칠 -> 1,2,3,4 -> 1 처리
    5부터 m개 페인트 칠 -> 5,6,7,8 -> 5 처리
    9부터 m개 페인트 칠 -> 9,10 -> 10 처리
    '''
    painted_end = 0
    count = 0
    for s in section:
        if s > painted_end:
            count += 1
            painted_end = s + m - 1
            # print("현재 구역:", s, "칠한 끝:", painted_end, "횟수:", count)
    return count
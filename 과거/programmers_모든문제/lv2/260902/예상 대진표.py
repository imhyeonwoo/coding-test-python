'''
https://school.programmers.co.kr/learn/courses/30/lessons/12985
'''
# 풀이
def solution(n,a,b):
    '''
    1 2 -> 1
                -> 1
    3 4 -> 2
                        -> 1
    5 6 -> 3
                -> 2
    7 8 -> 4
    
    다음 라운드 번호 = (x+1)//2
    '''
    cnt = 0
    while a != b:
        a = (a+1)//2
        b = (b+1)//2
        cnt += 1
    
    return cnt
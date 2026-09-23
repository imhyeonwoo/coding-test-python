'''
https://school.programmers.co.kr/learn/courses/30/lessons/12924
'''
'''
투포인터/슬라이딩 윈도우
- 투포인터 : 배열이나 수열에서 두 개의 위치 포인터를 움직이는 기법
- 슬라이딩 윈도우 : 연속된 구간(window)을 유지하면서 그 구간을 이동시키는 방식
'''
def solution(n):
    # 투포인터 : 윈도우의 양끝
    start = 1
    end = 1
    
    total = 1
    count = 0
    
    while start <= end:     # 윈도우 사이즈
        if total < n:
            end += 1
            total += end
            
        elif total > n:
            total -= start
            start += 1
        
        else:
            count+= 1
            total -= start
            start += 1
    
    return count
# 틀린 풀이 : 9.5 / 100.0
import heapq

def solution(A, B):
    '''
    5 1 3 7
    2 2 6 8
    '''
    fail = []
    heapq.heapify(fail)     # B에서 꺼낸 애들 중 실패한 애들 모음집
    heapq.heapify(B)
    
    answer = 0
    
    for a in A:
        temp = heapq.heappop(B)
        
        if temp <= a:
            heapq.heappush(fail, temp)
        else:
            answer += 1
            
    return answer


# 수정 풀이
'''
“B[b], 너는 지금 가장 약한 A[a]조차 못 이기네?
그러면 뒤에 있는 더 센 A들은 더더욱 못 이기니까 너는 버린다.”
'''
def solution(A, B):
    N = len(A)
    A.sort()
    B.sort()
    
    a = 0
    b = 0
    answer = 0
    
    while a < N and b < N:
        if B[b] <= A[a]:    # b자리에서 못 이길거면 버리기
            b += 1
        else:
            answer += 1
            a += 1
            b += 1
    
    return answer
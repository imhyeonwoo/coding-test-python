'''
정수 배열 arr과 정수 n이 매개변수로 주어집니다. 
arr의 길이가 홀수라면 arr의 모든 짝수 인덱스 위치에 n을 더한 배열을, 
arr의 길이가 짝수라면 arr의 모든 홀수 인덱스 위치에 n을 더한 배열을 return 하는 solution 함수를 작성해 주세요.
'''
# 나의 풀이
def solution(arr, n):
    length = len(arr)
    if length % 2 == 1:
        for i in range(length):
            if i % 2 == 0:
                arr[i] += n
    else:
        for i in range(length):
            if i % 2 == 1:
                arr[i] += n
                
    return arr

# 개선 : range(start, end+1, step)
'''
C에서 for (i = 1; i < 10; i += 2)
Python에서는 range(1, 10, 2)
'''
def solution(arr, n):
    N = len(arr)
    if N % 2:
        for i in range(0, N, 2): arr[i] += n
    else:
        for i in range(1, N, 2): arr[i] += n
    return arr
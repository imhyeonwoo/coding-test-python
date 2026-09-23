'''
문자열 배열 strArr가 주어집니다. 
배열 내의 문자열 중 "ad"라는 부분 문자열을 포함하고 있는 모든 문자열을 제거하고 
남은 문자열을 순서를 유지하여 배열로 return 하는 solution 함수를 완성해 주세요.
'''
# 풀이가 맞긴하고 정석적이지만 List Comprehension 복습 차원에서 오답노트
# 나의 풀이
def solution(strArr):
    answer = []
    for ch in strArr:
        if "ad" not in ch:
            answer.append(ch)
            
    return answer

# 리스트 컴프리헨션 사용 풀이
def solution(strArr):
    return [word for word in strArr if "ad" not in word]

# [담을 값 for 변수 in 반복할 대상 if 조건]
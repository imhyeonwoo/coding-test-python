'''
문자열 배열 strArr가 주어집니다. 
모든 원소가 알파벳으로만 이루어져 있을 때, 
배열에서 홀수번째 인덱스의 문자열은 모든 문자를 대문자로, 짝수번째 인덱스의 문자열은 모든 문자를 소문자로 바꿔서 반환하는 solution 함수를 완성해 주세요.
'''
# 기존 나의 풀이
def solution(strArr):
    for i in range(len(strArr)):
        strArr[i] = strArr[i].lower()
        if i % 2 == 1:
            strArr[i] = strArr[i].upper()
            
    return strArr

# 개선 : enumerate() 사용
    # 이유 : enumerate는 인덱스랑 요소 둘다 반환해주기 때문에 편리
def solution(strArr):
    for i, s in enumerate(strArr):
        if i % 2 == 0:
            strArr[i] = s.lower()       # lower()와 upper()가 원본 문자열을 직접 바꾸지 않고, 바뀐 새 문자열을 반환
        else:
            strArr[i] = s.upper()
    return strArr

# 리스트 컴프리헨션 버전
def solution(strArr):
    return [
        s.lower() if i % 2 == 0 else s.upper()
        for i, s in enumerate(strArr)
    ]
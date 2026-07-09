'''
'm'과 "rn"이 모양이 비슷하게 생긴 점을 활용해 문자열에 장난을 하려고 합니다. 
문자열 rny_string이 주어질 때, rny_string의 모든 'm'을 "rn"으로 바꾼 문자열을 return 하는 solution 함수를 작성해 주세요.
'''
# 틀린 나의 풀이
def solution(rny_string):
    for i in range(len(rny_string)):
        if rny_string[i] == "m":
            rny_string[i] = "rn"
    return rny_string

'''
문자열은 리스트처럼 특정 위치를 직접 수정할 수 없다.
파이썬 문자열은 불변 자료형이라서 이런 식으로 한 글자만 바꾸는 게 안 됨

- 문자열을 인덱싱, 슬라이싱은 가능
    - 인덱싱 : 한 글자 꺼내기
    - 슬라이싱 : 범위를 잘라서 꺼내기

- 직접 대입해서 수정은 X
    - (참고) 리스트는 가능함

- 문자열을 바꾸고 싶다면 새로운 문자열 만들어야 함
'''
def solution(rny_string):
    answer = ""
    
    for ch in rny_string:
        if ch == "m":
            answer += "rn"
        else:
            answer += ch
    
    return answer

# 정석 풀이 : replace() 함수 사용
def solution(rny_string):
    return rny_string.replace("m", "rn")
'''
- 문자열 전용 함수 : 문자열.replace(바꿀_문자열, 새_문자열)
- 바뀐 "새" 문자열을 반환함

- 코테에서는 문자열 치환 문제 나오면 replace()는 진짜 자주 씀.
'''
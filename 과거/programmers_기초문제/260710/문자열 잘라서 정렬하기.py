'''
문자열 myString이 주어집니다. 
"x"를 기준으로 해당 문자열을 잘라내 배열을 만든 후 사전순으로 정렬한 배열을 return 하는 solution 함수를 완성해 주세요.
단, 빈 문자열은 반환할 배열에 넣지 않습니다.
'''
# 나의 풀이(기존)
def solution(myString):
    temp = " "
    for ch in myString:
        if ch != "x":
            temp += ch
        else:
            # temp += " "
            temp += ""
    temp = sorted(temp.split())
    # print(temp)
    return temp

'''
맞긴 하지만 문제점
- 파이썬 문자열은 불변 자료형이라서, += 할 때마다 기존 문자열을 직접 수정하는 게 아니라 새 문자열을 계속 만들어냄
- 문자열을 계속 +=로 붙이면 비효율적일 수 있음.
- 지금 문제 정도에서는 통과될 수도 있지만, 습관상 긴 문자열에서는 += 누적을 조심하는 게 좋음.
'''

# 개선 : 문제는 "x" 기준으로 자르라고 함!! => "x"를 " " 공백으로 바꾼 다음 split()할 필요 x
def solution(myString):
    return sorted([s for s in myString.split("x") if s])
'''
myString.split("x") -> "x" 기준으로 문자열을 잘라줌

'''
def solution(myString):
    answer = []
    
    for s in myString.split("x"):
        if s != "":
            answer.append(s)
    
    return sorted(answer)
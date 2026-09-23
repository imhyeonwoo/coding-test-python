'''
문제 설명
문자 "A"와 "B"로 이루어진 문자열 myString과 pat가 주어집니다. 
myString의 "A"를 "B"로, "B"를 "A"로 바꾼 문자열의 연속하는 부분 문자열 중 
pat이 있으면 1을 아니면 0을 return 하는 solution 함수를 완성하세요.
'''
# 나의 풀이 (틀리진 않았지만...)
def solution(myString, pat):
    temp = ""
    count = 0
    for i in range(len(myString)):
        if myString[i] == "A":
            temp += "B"
        else:
            temp += "A"
    
    # 탐색 범위 길이 : len(pat)
    # len(temp) - len(pat) + 1만큼 iteration
    # temp[0:len(pat)], temp[1:len(pat)+1]
    for i in range(len(temp) - len(pat) + 1):
        if temp[i:len(pat)+i] == pat:
            count += 1
        else:
            pass
        
    return 1 if count != 0 else 0

# 개선
def solution(myString, pat):
    temp = ""
    for ch in myString:
        if ch == "A":
            temp += "B"
        else:
            temp += "A"
    return 1 if pat in temp else 0
'''
- 문자열에서 부분문자열 존재 여부는 in으로 확인할 수 있다.
- 인덱스가 필요 없으면 for ch in 문자열로 바로 순회할 수 있다.
- 개수를 세는 문제가 아니라 존재 여부만 확인하는 문제라면 찾는 순간 바로 반환하거나 in을 쓰면 된다.
'''
'''
문자열 myString이 주어집니다. myString에서 알파벳 "a"가 등장하면 전부 "A"로 변환하고, 
"A"가 아닌 모든 대문자 알파벳은 소문자 알파벳으로 변환하여 return 하는 solution 함수를 완성하세요.
'''
# 틀린 나의 풀이
def solution(myString):
    for ch in myString:
        if ch == "a":
            myString = myString.replace(ch, ch.upper())
        else:
            myString = myString.replace(ch, ch.lower())
    return myString

'''
일부 입력에서는 맞아보일 수 있음

가장 큰 문제는 대문자 "A"

문제 조건은:
소문자 "a" → "A"
대문자 "A" → 그대로 "A"
"A"가 아닌 다른 대문자 → 소문자
'''

# 개선
# 가장 간단한 풀이는 전체를 먼저 소문자로 만들고, 소문자 "a"만 "A"로 바꾸는 것
def solution(myString):
    return myString.lower().replace("a", "A")
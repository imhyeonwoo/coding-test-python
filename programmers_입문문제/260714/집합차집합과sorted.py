'''
PROGRAMMERS-962 행성에 불시착한 우주비행사 머쓱이는 외계행성의 언어를 공부하려고 합니다. 
알파벳이 담긴 배열 spell과 외계어 사전 dic이 매개변수로 주어집니다. 
spell에 담긴 알파벳을 한번씩만 모두 사용한 단어가 dic에 존재한다면 1, 존재하지 않는다면 2를 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120869
'''
# 나의 풀이
def solution(spell, dic):
    # cnt = 0
    temp = []
    for ch in dic:
        cnt = 0
        ch = set(ch)
        # print(ch, end = " ")
        for x in spell:
            if x in ch:
                cnt += 1
        temp.append(cnt)
    return 1 if len(spell) in temp else 2

# 나의 풀이를 좀 개선
def solution(spell, dic):
    for word in dic:
        cnt = 0
        chars = set(spell)

        for ch in spell:
            if ch in chars:
                cnt += 1
        
        if cnt == len(spell) and len(word) == len(spell):
            return 1
    
    return 2

# 더 좋은 답
def solution(spell, dic):
    spell = set(spell)

    for s in dic:
        if not spell - set(s):  # 차집합으로 빠진 문자 찾기
            return 1    # 조건을 만족하면 바로 반환

    return 2
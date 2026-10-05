# https://school.programmers.co.kr/learn/courses/30/lessons/12981
import math

def solution(n, words):
    stack = [words[0]]
    
    # 일단 몇 번째에서 끝나는지 찾고 누가 걸렸는지 나중에 찾기
    for i, word in enumerate(words[1:], start = 1):
        # 끝나는 조건 : 마지막 문자로 시작X or 이미 등장한 단어
        if stack[-1][-1] != word[0] or word in stack:
            who = i
            break
        
        stack.append(word)
    
    else:
        return [0, 0]
    
    number = who % n + 1
    turn = who // n + 1
    
    return [number, turn]

# [오답노트]
# 1. words를 임의로 반복할 필요 없음.
#    주어진 words 범위 안에서만 첫 탈락자를 찾으면 된다.
#
# 2. 처음에는 끝말 연결 조건만 확인하고,
#    "이전에 나온 단어 재사용 금지" 조건을 빼먹음.
#    탈락 조건:
#    - 직전 단어의 마지막 글자 != 현재 단어의 첫 글자
#    - 현재 단어가 이미 나온 단어
#
# 3. enumerate(words[1:])를 쓰면 i=0이 실제 words[1]이므로
#    원래 인덱스를 유지하려면 start=1을 쓰는 게 편하다.
#
# 4. 탈락한 단어의 0-based 인덱스가 i일 때
#    사람 번호 = i % n + 1
#    몇 번째 차례 = i // n + 1
#
# 5. / 는 실수 나눗셈이므로 차례 계산에는 // 사용.
#
# 핵심:
# 순환하는 사람 번호 -> %
# 몇 바퀴(몇 번째 차례) 돌았는지 -> //
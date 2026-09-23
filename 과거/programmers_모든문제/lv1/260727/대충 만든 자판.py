'''
https://school.programmers.co.kr/learn/courses/30/lessons/160586
'''
# 풀이
def solution(keymap, targets):
    # 자판 전체를 한 번 조사 -> 각 문자 최소 입력 횟수 딕셔너리
    min_press = {}
    for key in keymap:
        for i, ch in enumerate(key):
            press = i + 1
            
            if ch not in min_press:
                min_press[ch] = press
            else:
                # 기존 최소 횟수 vs 새로 찾은 횟수
                min_press[ch] = min(min_press[ch], press)
    
    answer = []
    for target in targets:
        cnt = 0
        for ch in target:
            if ch in min_press:
                cnt += min_press[ch]
            else:
                cnt = -1
                break   # 하나라도 입력할 수 없는 문자가 있으면 그 문자열 전체 결과가 -1로 확정되기 때문
        answer.append(cnt)
    
    return answer
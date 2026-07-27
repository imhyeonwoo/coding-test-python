'''
https://school.programmers.co.kr/learn/courses/30/lessons/155652
'''
'''
1. 복잡한 규칙을 자료구조로 단순화하기
    - 한 칸 이동
    → skip인지 확인
    → skip이면 또 이동
    → z를 넘으면 a로 이동
    (발상의 전환)
    - skip을 제외한 알파벳 목록을 먼저 만든다
    → 그 목록 안에서 index만큼 이동한다

2. 원형 구조에서는 %를 떠올리기
    - 알파벳 끝을 넘어가면 다시 처음으로 돌아옴
        next_index = (current_index + index) % len(alphabet)
'''
# 풀이
def solution(s, skip, index):
    possible_alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1) if chr(i) not in skip]
    # print(possible_alphabet)
    
    answer = ""
    for ch in s:
        current_index = possible_alphabet.index(ch)
        changed_index = (current_index + index) % len(possible_alphabet)
        answer += possible_alphabet[changed_index]
    return answer
'''
문자열은 한 번 생성되면 때려 죽여도 못 바꾼다...
- 파이썬 문자열은 한 번 만들어지면 내부 문자를 직접 바꿀 수 없는 불변 객체
'''
def solution(s):
    s = s.split()
    for ch in s:
        for i, word in enumerate(ch):
            if i % 2 == 0:
                word = word.upper()
            else:
                word = word.lower()
        print(ch)

'''
여기서 word를 아무리 바꿔도 ch는 안 바뀜
'''
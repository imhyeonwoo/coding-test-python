'''

'''
# 틀린 나의 풀이 : Edge 케이스 검사 안함..
def solution(s):
    words = s.split(" ")
    
    answer = []
    for word in words:
        temp = []
        if not word[0].isdigit():
            for i, ch in enumerate(word):
                if i == 0 and not ch.isdigit():
                    temp.append(ch.upper())
                elif not ch.isdigit():
                     temp.append(ch.lower())
                else:
                    temp.append(ch)    
        else:
            for i, ch in enumerate(word):
                if not ch.isdigit():
                    temp.append(ch.lower())
                else:
                    temp.append(ch)
        
        answer.append(''.join(temp))
        answer.append(" ")
    
    # print(answer)
    answer = ''.join(answer)
    # print(answer[:len(s)])
    
    return answer[:len(s)]


# 수정 풀이
def solution(s):
    # split(" ")을 사용해야 연속된 공백을 보존할 수 있다.
    words = s.split(" ")

    answer = []

    for word in words:
        # 연속 공백이 있으면 빈 문자열이 만들어진다.
        if word == "":
            answer.append("")
            continue

        temp = []

        if not word[0].isdigit():
            for i, ch in enumerate(word):
                if i == 0:
                    temp.append(ch.upper())
                else:
                    temp.append(ch.lower())
        else:
            for ch in word:
                temp.append(ch.lower())

        answer.append(''.join(temp))

    # 빈 문자열도 포함하여 합치므로 원래 공백 개수가 유지된다.
    return ' '.join(answer)
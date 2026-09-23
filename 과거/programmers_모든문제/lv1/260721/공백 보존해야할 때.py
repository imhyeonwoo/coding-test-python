def solution(s):
    answer_list = []
    answer = ""
    s = s.split(" ")    # 공백 개수를 그대로 보존해하므로 .split() 안됨
    for ch in s:
        changed = ""
        for i, word in enumerate(ch):
            if i % 2 == 0:
                changed += word.upper()
            else:
                changed += word.lower()
        answer_list.append(changed)
        
    for i, ch in enumerate(answer_list):
        if i != (len(answer_list) - 1):
            answer += (ch + " ")
        else:
            answer += ch
    return answer

# 별개로 위 코드 좀 개선 버전 : 현재 구조를 최대한 유지
def solution(s):
    answer_list = []
    words = s.split(" ")  # 연속된 공백과 앞뒤 공백을 보존

    for word in words:
        changed = ""

        for i, ch in enumerate(word):
            if i % 2 == 0:
                changed += ch.upper()
            else:
                changed += ch.lower()

        answer_list.append(changed)

    return " ".join(answer_list)

# 개선 버전 2 : 단어 변환도 join() 사용
    # 문자들을 리스트나 제너레이터 형태로 만든 뒤 join()하는 방식이 더 일반적
def solution(s):
    answer_list = []

    for word in s.split(" "):
        changed = "".join(
            ch.upper() if i % 2 == 0 else ch.lower()
            for i, ch in enumerate(word)
        )

        answer_list.append(changed)

    return " ".join(answer_list)

# 개선 버전 3 : 최종 간결 버전 : 단어 변환 결과도 바로 바깥쪽 join() 사용
def solution(s):
    return " ".join(
        "".join(
            ch.upper() if i % 2 == 0 else ch.lower()
            for i, ch in enumerate(word)
        )
        for word in s.split(" ")
    )
'''
https://school.programmers.co.kr/learn/courses/30/lessons/468370
- 완전 틀림
'''
# 풀이
def solution(message, spoiler_ranges):
    # 1. 모든 단어와 각 단어의 범위 구하기
    words = []

    start = 0

    for i in range(len(message) + 1):
        if i == len(message) or message[i] == " ":
            word = message[start:i]
            words.append((word, start, i - 1))
            start = i + 1

    # revealed_at[i]:
    # i번째 스포 구간을 눌렀을 때 완전히 공개되는 단어들
    revealed_at = [[] for _ in spoiler_ranges]

    # 스포가 아닌 영역에 등장한 단어
    normal_words = set()

    # 2. 각 단어가 어떤 스포 구간들과 겹치는지 확인
    for word, word_start, word_end in words:
        last_spoiler_index = -1

        for i, (spoiler_start, spoiler_end) in enumerate(spoiler_ranges):
            # 이후 스포 구간들은 단어보다 오른쪽에 있으므로 탐색 종료
            if spoiler_start > word_end:
                break

            # 두 구간이 겹침
            if word_start <= spoiler_end and spoiler_start <= word_end:
                last_spoiler_index = i

        if last_spoiler_index == -1:
            # 어떤 스포 구간과도 겹치지 않음
            normal_words.add(word)
        else:
            # 마지막으로 겹친 구간을 눌러야 완전히 공개됨
            revealed_at[last_spoiler_index].append(word)

    # 3. 스포 구간을 왼쪽부터 클릭하며 중요한 단어 판정
    answer = 0
    revealed_words = set()

    for words_in_range in revealed_at:
        for word in words_in_range:
            if word not in normal_words and word not in revealed_words:
                answer += 1

            # 중요 여부와 관계없이 공개된 스포 단어로 기록
            revealed_words.add(word)

    return answer
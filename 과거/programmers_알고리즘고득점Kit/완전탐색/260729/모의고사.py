'''
https://school.programmers.co.kr/learn/courses/30/lessons/42840
'''
# 나의 풀이
def solution(answers):
    one = [1, 2, 3, 4, 5]                   # len = 5
    two = [2, 1, 2, 3, 2, 4, 2, 5]          # len = 8
    three = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]  # len = 10
    
    scores = {
        1: 0, 2: 0, 3: 0
    }
    
    for i in range(len(answers)):
        if one[i % 5] == answers[i]:
            scores[1] += 1
        if two[i % 8] == answers[i]:
            scores[2] += 1
        if three[i % 10] == answers[i]:
            scores[3] += 1
    
    answer = []
    max_score = max(scores.values())
    for player, score in scores.items():
        if score == max_score:
            answer.append(player)
    
    return answer

'''
=================== 배워가야할 점 ===================
                  <동점자 처리 방식>

이 문제에서는 정렬보다 다음 사고가 중요합니다.

1. 최고 점수를 찾는다.
2. 최고 점수와 같은 사람을 모두 고른다.

코드로는:

max_score = max(scores.values())

for player, score in scores.items():
    if score == max_score:
        answer.append(player)

입니다.

“최댓값을 가진 원소를 모두 찾기” 유형에서 그대로 재사용할 수 있습니다.
'''
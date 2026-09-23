'''
https://school.programmers.co.kr/learn/courses/30/lessons/42584?language=python3
'''
# 스택/큐 자료구조로 못 푼 나의 풀이
def solution(prices):
    answer = [0 for _ in range(len(prices))]
    for i in range(len(prices)):
        for j in range(i+1, len(prices)):
            answer[i] += 1
            if prices[j] < prices[i]:
                break
    return answer

# 스택/큐 자료구조로 푼 풀이
'''
각 가격에 대해 : “언제 처음으로 나보다 낮은 가격이 나타나는가?”
- 스택에는 아직 가격이 떨어진 시점을 만나지 못한 인덱스를 저장
- stack에는 아직 답이 정해지지 않은 인덱스를 저장한다
    - 기간 = 현재 인덱스 - 과거 인덱스
'''
def solution(prices):
    answer = [0] * len(prices)
    stack = []

    for i in range(len(prices)):
        while stack and prices[stack[-1]] > prices[i]:
            past = stack.pop()
            answer[past] = i - past

        stack.append(i)

    last = len(prices) - 1

    while stack:
        past = stack.pop()
        answer[past] = last - past

    return answer
'''
뭔 소린지 도저히 모르겠음....
공부 더 하고 보기
참고할 사이트
https://lucathree.github.io/algorithm/stackque2/
https://velog.io/@chaegil15/%ED%94%84%EB%A1%9C%EA%B7%B8%EB%9E%98%EB%A8%B8%EC%8A%A4%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8A%A4%ED%83%9D%ED%81%90-%EC%A3%BC%EC%8B%9D%EA%B0%80%EA%B2%A9
'''
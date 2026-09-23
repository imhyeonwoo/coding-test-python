'''
'''
# 맞췄지만 시간복잡도는 O(nlogn + n²) = O(n²)인 나의 풀이
def solution(citations):
    n = len(citations)  # 논문 개수
    citations.sort()
    
    temp = []
    for i in range(n + 1):
        h = i
        cnt = 0
        for c in citations:
            if c >= h:
                cnt += 1
        if cnt >= h:
            temp.append(h)
    return max(temp)


'''
1. 현재 풀이에서는 정렬이 필요하지 않음
2. 리스트를 만들지 않고 최댓값만 저장 가능
'''
# 개선 풀이 1 : 시간복잡도는 해결되지 않음
def solution(citations):
    n = len(citations)
    answer = 0

    for h in range(n + 1):
        cnt = 0

        for citation in citations:
            if citation >= h:
                cnt += 1

        if cnt >= h:
            answer = h

    return answer

# 개선 풀이 2
# "정렬된 인덱스가 원소의 개수를 알려준다는 원리"
'''
정렬      -> O(n log n)
한 번 순회 -> O(n)
=> O(n log n)
'''
def solution(citations):
    citations.sort()

    n = len(citations)

    for i in range(n):
        h = n - i

        if citations[i] >= h:
            return h

    return 0
'''
- "정렬"하면 값뿐만 아니라 "개수 정보도 얻을 수 있다"
    - 인덱스 2의 값이 3이라는 것은 단순히 값 하나만 뜻하지 않음
      : 인덱스 2부터 끝까지 3개의 값이 모두 3 이상이다.

- (n - i)는 현재부터 끝까지의 원소 개수
    - 길이가 n인 리스트에서 인덱스 i부터 끝까지의 원소 개수 == (n - i)
'''
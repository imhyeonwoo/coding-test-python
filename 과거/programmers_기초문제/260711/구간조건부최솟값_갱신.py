'''
정수 배열 arr와 2차원 정수 배열 queries이 주어집니다. queries의 원소는 각각 하나의 query를 나타내며, [s, e, k] 꼴입니다.

각 query마다 순서대로 s ≤ i ≤ e인 모든 i에 대해 k보다 크면서 가장 작은 arr[i]를 찾습니다.

각 쿼리의 순서에 맞게 답을 저장한 배열을 반환하는 solution 함수를 완성해 주세요.
단, 특정 쿼리의 답이 존재하지 않으면 -1을 저장합니다.
'''
def solution(arr, queries):
    answer = []
    for s, e, k in queries:
        minimum = 1000000               
        for i in range(s, e+1):
            if k < arr[i] < minimum:
                minimum = arr[i]
        if minimum == 1000000:
            answer.append(-1)
        else:
            answer.append(minimum)
    return answer


# 조금 더 개선
def solution(arr, queries):
    answer = []
    for s, e, k in queries:
        minimum = float('inf')               
        for i in range(s, e+1):
            if k < arr[i] < minimum:
                minimum = arr[i]
        answer.append(-1 if minimum == float('inf') else minimum)
    return answer

# ================ 공부 ================
def solution(arr, queries):
    answer = []

    # queries의 각 원소는 [s, e, k] 형태이므로
    # for문에서 바로 s, e, k로 언패킹할 수 있다.
    for s, e, k in queries:

        # 아직 조건을 만족하는 값을 찾지 못했다는 표시용 초기값.
        # arr 원소의 최댓값보다 큰 값을 사용해야 한다.
        minimum = 1000000

        # 인덱스 s부터 e까지 확인한다.
        # range의 끝값은 포함되지 않으므로 e + 1까지 설정한다.
        for i in range(s, e + 1):

            # arr[i]가 k보다 크면서,
            # 지금까지 찾은 minimum보다 작을 때만 갱신한다.
            if k < arr[i] < minimum:
                minimum = arr[i]

        # 주의:
        # answer에 값을 추가하는 부분은 안쪽 for문이 끝난 뒤에 있어야 한다.
        # 쿼리 하나당 결과 하나만 저장해야 하기 때문이다.
        if minimum == 1000000:
            # minimum이 초기값 그대로라면
            # k보다 큰 값이 하나도 없었다는 뜻이다.
            answer.append(-1)
        else:
            answer.append(minimum)

    return answer
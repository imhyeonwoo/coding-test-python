'''
정수 배열 numbers가 주어질 때,
각 원소의 오른쪽에서 처음 만나는 자신보다 엄격하게 작은 수를 찾아 반환
존재하지 않으면 -1을 반환
'''
def solution(array):
    N = len(array)
    answer = [-1] * N

    stack = []

    for i, num in enumerate(array):
        while stack and array[stack[-1]] > num:
            idx = stack.pop()
            answer[idx] = num

        stack.append(i)
    
    print(answer)
    return answer


if __name__ == "__main__":
    numbers = [5, 3, 4, 2, 6]
    solution(numbers)   # [3, 2, 2, -1, -1]


'''
[단조 스택 - 오른쪽에서 처음 만나는 작은 수]

정수 배열 numbers가 주어질 때,
각 원소의 오른쪽에서 처음 만나는 자신보다 엄격하게 작은 수를 찾아 반환.
존재하지 않으면 -1을 반환.

핵심 개념
1. 아직 뒷 작은수를 찾지 못한 원소의 '인덱스'를 stack에 저장한다.
2. 현재 숫자(num)가 stack의 top에 해당하는 숫자보다 작으면,
   현재 숫자가 해당 원소의 뒷 작은수이므로 pop하고 정답을 기록한다.
3. 현재 숫자 하나가 이전 여러 원소의 정답이 될 수 있으므로 if가 아닌 while을 사용한다.
4. 더 이상 해결할 원소가 없으면 현재 인덱스를 stack에 추가한다.
5. stack에 남은 값들은 아래에서 위로 단조 증가(같은 값 허용)한다.

시간복잡도: O(N) - 각 인덱스는 push 1번, pop 최대 1번
공간복잡도: O(N) - answer 및 stack
'''
def solution(array):
    N = len(array)
    answer = [-1] * N  # 뒷 작은수가 없는 원소는 -1로 유지

    stack = []  # 아직 뒷 작은수를 찾지 못한 원소의 인덱스 저장

    for i, num in enumerate(array):
        # stack[-1]: 가장 최근에 저장한 원소의 인덱스
        # array[stack[-1]]: 해당 인덱스의 실제 숫자
        #
        # 이전 숫자 > 현재 숫자라면 현재 숫자가 이전 숫자의 뒷 작은수
        # 같은 숫자는 뒷 작은수가 아니므로 >=가 아닌 > 사용
        # 현재 숫자로 여러 원소를 해결할 수 있으므로 while 사용
        while stack and array[stack[-1]] > num:
            idx = stack.pop()   # 뒷 작은수를 찾은 인덱스 제거
            answer[idx] = num   # 해당 원소의 정답을 현재 숫자로 확정

        # 현재 숫자도 아직 자신의 뒷 작은수를 찾지 못했으므로 저장
        # 이후 등장하는 숫자와 비교하기 위해 인덱스를 push
        stack.append(i)

    # 끝까지 stack에 남은 원소들은 뒷 작은수가 없으므로 -1 유지
    print(answer)
    return answer


if __name__ == "__main__":
    numbers = [5, 3, 4, 2, 6]
    solution(numbers)  # [3, 2, 2, -1, -1]
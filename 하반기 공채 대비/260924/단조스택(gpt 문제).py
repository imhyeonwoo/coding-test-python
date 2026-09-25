'''
문제 설명
어느 연구소에서는 매시간 온도를 측정하여 정수 배열 temperatures에 기록합니다.
각 시간에 대해, 현재 온도보다 엄격하게 낮은 온도가 처음 나타날 때까지 몇 시간이 걸리는지 구하려고 합니다.
만약 이후에 현재 온도보다 낮은 온도가 한 번도 나타나지 않는다면 0을 기록합니다.
모든 시간에 대한 결과를 배열에 담아 반환하는 solution 함수를 작성하세요.

제한사항
- 4 ≤ len(temperatures) ≤ 1,000,000
- -30 ≤ temperatures[i] ≤ 50
- 동일한 온도가 연속해서 등장할 수 있습니다.

입출력 예시
temperatures	                return
[25, 27, 24, 23]	        [2, 1, 1, 0]
[30, 28, 28, 25, 27]	    [1, 2, 1, 0, 0]
[20, 21, 22, 23]	        [0, 0, 0, 0]

예시 1 설명
temperatures = [25, 27, 24, 23]
- 0번 시간의 온도 25는 2시간 뒤 24에서 처음 낮아집니다.
- 1번 시간의 온도 27은 1시간 뒤 24에서 처음 낮아집니다.
- 2번 시간의 온도 24는 1시간 뒤 23에서 처음 낮아집니다.
- 3번 시간 이후에는 기록이 없으므로 0입니다.
따라서 [2, 1, 1, 0]을 반환합니다.
'''
def solution(temperatures):
    answer = [0] * len(temperatures)
    stack = []
    
    for i, temp in enumerate(temperatures):
        
        while stack and temperatures[stack[-1]] > temp:
            idx = stack.pop()
            answer[idx] = i - idx

        stack.append(i)
    
    return answer


if __name__ == "__main__":
    temperatures = [25, 27, 24, 23]
    '''
    25 -> [25]
    27 -> [25,27]
    24 -> 27 해결, 25 해결 -> [24]
    23 -> 24 해결 -> [23]
    '''
    print(solution(temperatures))

    temperatures = [30, 28, 28, 25, 27]
    print(solution(temperatures))
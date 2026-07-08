# 기존
def solution(num_list):
    answer = 0
    count = 0
    for i in num_list:
        if i < 0:
            answer = count
            break
        else:
            answer = -1
        count += 1
    return answer

# 개선 : enumerate() 사용 => 리스트를 돌면서 “몇 번째인지”와 “값”을 동시에 꺼내주는 함수
# enumerate() : index와 value가 모두 필요한 문제에서 자주 사용되므로 중요!!
def solution(num_list):
    for i, num in enumerate(num_list):
        if num < 0:
            return i
    
    return -1
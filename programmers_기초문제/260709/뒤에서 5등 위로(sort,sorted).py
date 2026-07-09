'''
정수로 이루어진 리스트 num_list가 주어집니다. 
num_list에서 가장 작은 5개의 수를 제외한 수들을 오름차순으로 담은 리스트를 return하도록 solution 함수를 완성해주세요.
'''
def solution(num_list):
    answer = []
    # num_list = sorted(num_list)
    num_list.sort()
    
    answer = num_list[5:]
    return answer

# sorted() 함수와 sort() 함수
'''
- sorted()는 내장함수
sorted(리스트)

- sort()는 리스트 전용 함수
리스트.sort()
    - sort()의 반환값은 None임
    def solution(arr):
        arr.sort()
        return arr
    형태로 해야함
'''
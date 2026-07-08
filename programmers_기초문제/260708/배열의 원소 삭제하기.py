'''
정수 배열 arr과 delete_list가 있습니다. 
arr의 원소 중 delete_list의 원소를 모두 삭제하고 
남은 원소들은 기존의 arr에 있던 순서를 유지한 배열을 return 하는 solution 함수를 작성해 주세요.
'''
def solution(arr, delete_list):
    delete_set = set(delete_list)
    # arr = [x for x in arr not in delete_list]
    arr = [x for x in arr if x not in delete_set]
    return arr

# 리스트 컴프리헨션은 기본 구조
    # [결과값 for 원소 in 반복대상 if 조건]

# set을 만든 건 방향 좋음. 존재 여부 확인은 list보다 set이 빠르니까.
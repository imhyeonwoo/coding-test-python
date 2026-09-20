'''
https://school.programmers.co.kr/learn/courses/30/lessons/42885
'''
def solution(people, limit):
    people.sort()
    
    left = 0
    right = len(people) - 1
    count = 0
    
    while left <= right:
        if people[left] + people[right] > limit:    # 현재 제일 가벼운 애랑 제일 무거운 애 합이 넘어가버림
            # right에 있는 사람 혼자 태워야 함
            count += 1
            right -= 1
        else:   # 제일 무거운 애 입장에서 -> 
            left += 1
            right -= 1
            count += 1
    
    return count
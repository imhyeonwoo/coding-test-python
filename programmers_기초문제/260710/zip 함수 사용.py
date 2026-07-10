'''
오늘 해야 할 일이 담긴 문자열 배열 todo_list와 각각의 일을 지금 마쳤는지를 나타내는 boolean 배열 finished가 매개변수로 주어질 때, 
todo_list에서 아직 마치지 못한 일들을 순서대로 담은 문자열 배열을 return 하는 solution 함수를 작성해 주세요.
'''
# 맞긴했지만 나의 풀이
def solution(todo_list, finished):
    answer = []
    for i in range(len(todo_list)):
        if not finished[i]:
            answer.append(todo_list[i])
            
    return answer

# 개선 : zip 함수 사용
'''
zip()은 여러 반복 가능한 자료를 같은 인덱스끼리 묶어주는 함수
- 사전(dict)을 만드는 함수가 아니라, 같은 위치의 값들을 튜플로 묶어주는 함수
'''

'''
names = ["철수", "영희", "민수"]
scores = [90, 80, 70]

print(list(zip(names, scores)))

=> 결과 : [("철수", 90), ("영희", 80), ("민수", 70)]
'''

def solution(todo_list, finished):
    answer = []

    for todo, is_finished in zip(todo_list, finished):
        if not is_finished:
            answer.append(todo)

    return answer
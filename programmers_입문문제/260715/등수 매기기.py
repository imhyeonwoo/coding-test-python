'''
영어 점수와 수학 점수의 평균 점수를 기준으로 학생들의 등수를 매기려고 합니다. 
영어 점수와 수학 점수를 담은 2차원 정수 배열 score가 주어질 때, 
영어 점수와 수학 점수의 평균을 기준으로 매긴 등수를 담은 배열을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120882
'''
def solution(score):
    answer = []
    english, math = list(zip(*score))
    means = []
    
    for i in range(len(english)):
        means.append(english[i] + math[i])
    
    sorted_means = sorted(means, reverse = True)
    
    for mean in means:
        answer.append(sorted_means.index(mean) + 1)

    return answer
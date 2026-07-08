'''
정수 리스트 num_list와 찾으려는 정수 n이 주어질 때, 
num_list안에 n이 있으면 1을 없으면 0을 return하도록 solution 함수를 완성해주세요.
'''

# 방향은 맞았지만 C와 다르게 True, False를 return함을 잊지 말자!!
def solution(num_list, n):
    return int(n in num_list)

# int로 캐스팅!!
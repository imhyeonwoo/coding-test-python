'''
정수가 담긴 리스트 num_list가 주어집니다. 
num_list의 홀수만 순서대로 이어 붙인 수와 짝수만 순서대로 이어 붙인 수의 합을 return하도록 solution 함수를 완성해주세요.
'''
def solution(num_list):
    answer = 0
    odd = ''
    even = ''
    
    for i in num_list:
        if i % 2 == 1:
            # odd += i      # i는 num_list에서 꺼낸 값이라 정수(int)
            odd += str(i)
        else:
            even += str(i)
    answer = int(odd) + int(even)

    return answer
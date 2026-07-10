'''
단어가 공백 한 개 이상으로 구분되어 있는 문자열 my_string이 매개변수로 주어질 때, 
my_string에 나온 단어를 앞에서부터 순서대로 담은 문자열 배열을 return 하는 solution 함수를 작성해 주세요.
'''
def solution(my_string):
    return my_string.split()

'''
입출력 예
      my_string	                      result
" i    love  you"	    ->      ["i", "love", "you"]
"    programmers  "	    ->       ["programmers"]


맞긴 했지만 입력은 문자열, 출력을 리스트인게 이해가 안돼서 오답노트 작성
- split()은 문자열을 잘라서 각 조각을 리스트에 담아 반환하는 문자열 메서드
'''
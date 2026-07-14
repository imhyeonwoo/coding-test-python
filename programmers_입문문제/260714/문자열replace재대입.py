'''
영어가 싫은 머쓱이는 영어로 표기되어있는 숫자를 수로 바꾸려고 합니다.
문자열 numbers가 매개변수로 주어질 때, numbers를 정수로 바꿔 return 하도록 solution 함수를 완성해 주세요.

입출력 예
              numbers                    result
"onetwothreefourfivesixseveneightnine"	123456789
        "onefourzerosixseven"             14067
https://school.programmers.co.kr/learn/courses/30/lessons/120894
'''
def solution(numbers):
    d = {
        "zero" : 0,
        "one" : 1,
        "two" : 2,
        "three" : 3,
        "four" : 4,
        "five" : 5,
        "six" : 6,
        "seven" : 7,
        "eight" : 8,
        "nine" : 9
    }

    for word in d:
        if word in numbers:
            # 문자열은 불변 객체이므로 replace() 결과를 다시 변수에 저장해야 한다.
            numbers = numbers.replace(word, str(d[word]))   

    return int(numbers)
/*
https://school.programmers.co.kr/learn/courses/30/lessons/120826?language=c
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char* solution(const char* my_string, const char* letter) {
    char* answer = (char*)malloc(strlen(my_string) + 1);

    int j = 0;

    for (int i = 0; my_string[i] != '\0'; i++) {
        if (my_string[i] != letter[0]) {
            answer[j] = my_string[i];
            j++;
        }
    }

    answer[j] = '\0';

    return answer;
}

/*
- C에는 Python과 달리 문자열 타입 없음
    - 문자열은 여러 char를 배열로 저장
    - ex) char str[] = "ABC";
    - 메모리에서의 모습
        주소       값
        1000      'A'
        1001      'B'
        1002      'C'
        1003      '\0'  -> 문자열 여기서 끝났음 알려주는 특수 문자

- malloc : 함수가 끝난 뒤에도 결과 문자열이 살아있게 만들기
*/
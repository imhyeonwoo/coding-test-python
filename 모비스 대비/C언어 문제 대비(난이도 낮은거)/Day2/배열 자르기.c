#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

// numbers_len은 배열 numbers의 길이입니다.
int* solution(int numbers[], size_t numbers_len, int num1, int num2) {
    // return 값은 malloc 등 동적 할당을 사용해주세요. 할당 길이는 상황에 맞게 변경해주세요.
    int len = num2 - num1 + 1;
    int* answer = (int*)malloc(len * sizeof(int));
    for (int i = 0; i < len; i++) {
        answer[i] = numbers[num1+i];
    }
    /* 
    0 1 2 3 4
      |   |
      0 1 2
    */
    return answer;
}
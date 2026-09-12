#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

char* solution(const char* phone_number) {
    char* answer = (char*)malloc(sizeof(char) * (strlen(phone_number) + 1));
    for (int i = 0; i < strlen(phone_number)-4; i++) {
        answer[i] = '*';
    }
    for (int i = strlen(phone_number)-4; i < strlen(phone_number); i++) {
        answer[i] = phone_number[i];
    }
    answer[strlen(phone_number)] = '\0';
    return answer;
}

/*
"abc"

'a' 'b' 'c' '\0'
 0   1   2    3


아래 두 개 세트라고 생각하기
malloc(sizeof(char) * (len + 1));
answer[len] = '\0';
*/
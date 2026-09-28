#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

int* solution(long long n) {
    int* answer = (int*)malloc(sizeof(int)*12);     // 최대 11자리수
    
    int i = 0;
    
    while (n > 0) {
        answer[i++] = n % 10;
        n /= 10;
    }
    
    answer[i] = '\0';
    
    return answer;
}
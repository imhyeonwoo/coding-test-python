#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>
#include <math.h>

int* solution(int n) {
    int cnt = 0;
    for (int i = 1; i <= (int)(sqrt(n)); i++) {
        if (n % i == 0)
            cnt++;
    }
    cnt *= 2;
    printf("%d\n", cnt);
    
    int* answer = (int*)malloc(cnt * sizeof(int));
    int j = 0;
    
    for (int i = 1; i <= n; i++) {
        if (n % i == 0) {
            answer[j] = i;
            j++;
        }
    }
    
    return answer;
}
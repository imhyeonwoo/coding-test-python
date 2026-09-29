#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

bool solution(const char* s) {
    
    int len = strlen(s);
    
    if (len != 4 && len != 6)       // ||의 반대는 &&
        return false;
    
    for (int i = 0; i < len; i++) {
        if (s[i] < '0' || s[i] > '9')
            return false;
    }
    
    return true;
}
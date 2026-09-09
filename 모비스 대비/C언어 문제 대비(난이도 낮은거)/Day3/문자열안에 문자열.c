#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

int solution(const char* str1, const char* str2) {
    return strstr(str1, str2) != NULL ? 1 : 2;
}

/*
1. 문자열 길이
strlen(s)

2. 문자열 비교
strcmp(a, b)

3. 부분 문자열 찾기
strstr(str1, str2)

4. 문자 찾기
strchr(s, c)

5. 문자열 복사
strcpy(dest, src)
*/
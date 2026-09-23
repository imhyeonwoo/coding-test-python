#include <stdio.h>
#include <string.h>

int main() {
    char s1[100] = "hello world";
    char s2[100] = "hello";

    // 1. strlen : 문자열 길이
    int len1, len2;
    len1 = strlen(s1);
    len2 = strlen(s2);
    printf("%d %d\n", len1, len2);

    // 2. strcmp : 문자열 비교
    if (strcmp(s1, s2) == 0) 
        printf("same\n");
    else
        printf("different\n");
    /*
    strcmp(a, b) == 0   // 같음
    strcmp(a, b) < 0    // a가 사전순으로 앞
    strcmp(a, b) > 0    // a가 사전순으로 뒤
    */

    // 3. strstr : 부분 문자열 찾기
    if (strstr(s1, s2))
        printf("%s in %s\n", s2, s1);
    
    if (strstr(s1, "world"))
        printf("world in %s\n", s1);
    
    if (!strstr(s1, "fuck"))
        printf("no\n");

    // 4. strchr : 문자 하나 찾기
    if (strchr(s1, 'w'))
        printf("w in %s\n", s1);

    return 0;
}
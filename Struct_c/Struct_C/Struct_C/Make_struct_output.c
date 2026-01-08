#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

// 구조체 선언
typedef struct {
    double v;
    int t;
    char c;
} save_type;

int main() {
    
    // 구조체 변수 s에 데이터 삽입
    save_type s = { 7.5f, 15, 'A' }; 
    
    // output 파일에 구조체 변수 s를 저장
    FILE* f = fopen("output", "w"); 
    fwrite(&s, sizeof(save_type), 1, f);
    fclose(f);

    return 0;
}
#include <stdio.h>


int main() {
    int N;
    scanf("%d", &N);
    for (int i = 0; i < N; i++) {
        for (int a = 0; a < N - i - 1; a++) {
            printf(" ");
        }
        for (int b = 0; b < i + 1; b++) {
            printf("*");
        }
        printf("\n");
    }
  

}
#include <stdio.h>


int main() {
	int a, n,c;
	scanf("%d", &a);
	for (n = 1; n <= a; n++) {
		for (c = 1; c <= n; c++) {
			printf("*");
		}
		printf("\n");
	}


}
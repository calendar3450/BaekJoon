#include <stdio.h>


int main() {
	int a, b, c, n, sum;
	scanf("%d", &a);
	for (n = 1; n <= a; n++) {
		scanf("%d %d", &b, &c);
		sum = b + c;
		printf("%d\n", sum);
	}
}
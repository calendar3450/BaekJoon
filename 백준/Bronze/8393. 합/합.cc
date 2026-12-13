#include <stdio.h>


int main() {
	int n, a, sum;
	scanf("%d", &a);
	sum = 0;
	for (n = 1; n <= a; n++) {
		sum += n;
		
	}
	printf("%d\n", sum);
}
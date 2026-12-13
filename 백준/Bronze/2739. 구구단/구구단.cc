#include <stdio.h>
int main()
{
int a,i;
scanf("%d",&a);
if(a>=1 && a<=9)
{
for(i=1;i<=9;i++)
{
printf("%d * %d = %d\n", a, i, a*i);
}
}
return 0;
}
#include <stdio.h>
int main (){
 int *ptr ;
 int x;
 ptr= &x;
 *ptr = 0;
 printf("*ptr= %d\n", *ptr);

 *ptr += 5;
 printf("*ptr= %d\n", *ptr);

 (*ptr)++ ;
 printf("*ptr= %d\n", *ptr);

 
 return 0;
}
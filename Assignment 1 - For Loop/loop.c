/******************************************************************************
Daunte Williamson
9-29-2026
loop.c
fill in the code for workshop week 1
Write a C program to sum the squares from 1 to N and print the result
******************************************************************************/
#include <stdio.h>

int main(void)
{
  int N;
  int sum = 0;
  int i = 0; //For loop iterator

  // get N from terminal
  printf("Please enter a number: ");
  scanf("%d", &N);

  //compute the sum
  for (i = 0; i <= N; i++) {
    sum += (i * i);
  }

  //print the sum
  printf("The sum of all integer squares up to  %d is %d\n", N, sum);

  return 0;
}

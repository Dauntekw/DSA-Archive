#include <stdlib.h>
#include <stdio.h>

void segFault(int * ptr) {
  *ptr = 1;
}

void overPushArray(int* in, int amount) {
  int i = 1;
  for (i = 1; i < amount; i++) {
    in[i] += in[i - 1];
  }
}

int main(void)
{
  int input = 0;
  int *arr;
  while(1) {
    printf("What error do you want?\n1. Segmentation Fault\n2. Array out of bounds\n3. Exit\n");
    scanf("%d", &input);
    switch(input) {
      case 1:
        segFault(NULL);
        break;
      case 2:
        arr = malloc(sizeof(int) * 3);
        overPushArray(arr, 20);
        free(arr);
        break;
      case 3:
        return 0;
    }
  }
  return 0;
}
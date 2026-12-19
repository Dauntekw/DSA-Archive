/**
name: Daunte' Williamson

work with members of your team if possible.
if you get stuck, ask them
if they don't know, ask us

fill in the code for workshop week 2
create a static array of 10 ints
create a dynamic array of 10 ints
create a dynamic array of 20 ints and copy the smaller
dynamic array to the larger
*/
#include <stdio.h>
#include <stdlib.h>

//Prints the passed array in a single line if possible, then starts new line.
void print_array(int arr[], int size) {
  int i = 0;
  for (i = 0; i < size - 1; i++) {
    printf("%d ,", arr[i]);
  }
  printf("%d\n", arr[size - 1]);
}

//Sets all indicies of array to 0
void clear_array(int arr[], int size) {
  int i = 0;
  for (i = 0; i < size; i++) {
    arr[i] = 0;
  }
}

//Copies all values of smaller array to larger one
void copy_array(int large[], int l_size, int small[], int s_size) {
  int i = 0;
  clear_array(large, l_size);
  for (i = 0; i < s_size; i++) {
    large[i] = small[i];
  }
}

//Fills array with values equal to index + size
void fill_array(int arr[], int size) {
  int i = 0;
  for (i = 0; i < size; i++) {
    arr[i] = i + size;
  }
}


int main()
{
  int N1 = 10;
  int N2 = 20;

  int size = 12;

  int small_size = 0;
  int large_size = 0;

  // you can get these using scanf
  printf("How big you want it?\n");
  scanf("%d", &large_size);
  printf("How small?\n");
  scanf("%d", &small_size);

  // create stat_array
  int stat_array_small[N1];
  int stat_array_large[N2];

  // create dyn_array_small
  int *dyn_array_small = malloc(sizeof(int) * small_size);
  // create dyn_array_large
  int *dyn_array_large = malloc(sizeof(int) * large_size);

  fill_array(dyn_array_small, small_size);
  fill_array(dyn_array_large, large_size);

  // copy small to large
  copy_array(stat_array_large, N2, stat_array_small, N1);
  copy_array(dyn_array_large, large_size, dyn_array_small, small_size);

  // do error checking, i.e small <= large
  if (small_size > large_size) {
    printf("Whoops??? Your small is large, and your large is small!\n");
  } else {
    // print large
    printf("---------Static  Arrays----------\n");
    print_array(stat_array_large, N2);
    printf("---------Dynamic Arrays----------\n");
    print_array(dyn_array_large, large_size);

    // free dyn_array_small
    free(dyn_array_small);
    dyn_array_small = NULL;
  }
  return 0;
}

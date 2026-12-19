/*
* Daunte' Williamson
* Systems PDC Workshop 7
*/

#include <omp.h>
#include <stdio.h>

#define N 200000 //Size of the big array in exercise 3
#define NT 4 //Number of threads to use
#define thd_id omp_get_thread_num
#define thd_cnt omp_get_num_threads

void exercise1(void) {
  printf("Before...\n");

  #pragma omp parallel num_threads(NT)
  {
    printf("During...");
    printf("This is thread %d of %d\n", thd_id(), thd_cnt());
  }
  printf("After...\n");
}

void exercise2(void) {
  int* array = malloc(12 * sizeof(int));
  int i;
  #pragma omp parallel shared(array) num_threads(NT)
  {
    printf("This is thread %d of %d\n", thd_id(), thd_cnt());
    #pragma omp for
    for (i = 0; i < 12; i++) {
      array[i] = i + 1;
      printf("Thread %d slotting %d at index %d\n", thd_id(), i + 1, i);
    }
  }
  printf("Done populating %d elements!\n", 12);
  for (i = 0; i < 12; i++) {
    printf("%d\n", array[i]);
  }
}


void exercise3_noRace(void) {
  int* array = malloc(N * sizeof(int));
  int i;
  
  #pragma omp parallel for num_threads(NT)
  for (i = 0; i < N; i++) {
    array[i] = i+1;
  }
  
  long sum = 0;
  #pragma omp parallel shared(sum) num_threads(NT)
  {
    int x;
    long local_sum = 0;
    printf("This is thread %d of %d\n", thd_id(), thd_cnt());
    #pragma omp for
    for (x = 0; x < N; x++) {
      local_sum += array[x];
    }

    #pragma omp critical
    {
      sum += local_sum;
    }
  }
  printf("The sum is %ld\n", sum);
}

void exercise3_race(void) {
  int* array = malloc(N * sizeof(int));
  int i;
  #pragma omp parallel for num_threads(NT)
  for (i = 0; i < N; i++) {
    array[i] = i + 1;
  }
  long sum = 0;
  #pragma omp parallel num_threads(NT)
  {
    printf("This is thread %d of %d\n", thd_id(), thd_cnt());
    #pragma omp for
    for (i = 0; i < N; i++) {
      sum += array[i];
    }
  }
  printf("The sum is %lu\n", sum);
}

void printMenu(void) {
  printf("\
What exercise do yo want to see?\n\
1. Print threads\n\
2. Fill array\n\
3. Sum array (Race Condition)\n\
4. Sum array (No Race Condition)\n\
0. Exit\n"
  );
}

int main(void)
{ 
  int s = 1;
  while(s) {
    printMenu();
    scanf("%d", &s);
    switch(s) {
      case 1:
        exercise1();
      break;
      case 2:
        exercise2();
      break;
      case 3:
        exercise3_race();
      break;
      case 4:
        exercise3_noRace();
      break;
    }
  }
  return 0;
}

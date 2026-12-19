#ifndef SORT_H
#define SORT_H

template <typename T>
int partition(T *array, int low, int high) {
  int end = high - 1; //Account for high == size not last index
  int pivotIndex = (low + end) / 2;
  auto pivot = array[pivotIndex];
  int i = low;

  array[end].swap(array[pivotIndex]);

  for(int j = low; j < end; j++) {
    if (array[j] <= pivot) {
      array[j].swap(array[i]);
      i += 1;
    }
  }
  array[i].swap(array[end]);

  return i;
}

template <typename T>
void sort(T *array, int low, int high) {
  if (low >= high)
    return;

  int pivot = partition(array, low, high);

  sort(array, low, pivot);
  sort(array, pivot + 1, high);
}

#endif

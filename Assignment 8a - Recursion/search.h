#ifndef SEARCH_H
#define SEARCH_H

template <typename T>
int search(T& key, const T *array, int low, int high)
{
  if (low > high) {
    return -1;
  }

  int mid = (low + high) / 2;
  int comp = key.compare(array[mid]);

  if (comp == 0)
    return mid;

  if (comp < 0)
    return search(key, array, low, mid - 1);
  
  return search(key, array, mid + 1, high);
}

#endif

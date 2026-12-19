#include <stdio.h>
#include "linkedlist.h"

void print(const int& n)
{
	printf("%d\n", n);
}

int main(void)
{
	LinkedList<int> list;
	for (int i = 0; i < 10; i++) {
		list.append(i);
	}

	list.insertAfter(5, 42);
	list.deleteAt(8);
	list.insertBefore(0, 23);
	list.reverseForEach(print);
}
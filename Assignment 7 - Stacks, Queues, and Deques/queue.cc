#include <stdio.h>
#include "queue.h"

int main(int argc, char *argv[])
{
	Queue<char*> q;
	for (int i = 1; i < argc; i++) {
		q.enqueue(argv[i]);
	}

	while (!q.isEmpty()) {
		printf("%s\n", q.dequeue());
	}
}

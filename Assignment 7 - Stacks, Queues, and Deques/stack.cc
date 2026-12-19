#include <stdio.h>
#include "stack.h"

int main(int argc, char *argv[])
{
	Stack<char*> s;
	for (int i = 1; i < argc; i++) {
		s.push(argv[i]);
	}

	while (!s.isEmpty()) {
		printf("%s\n", s.pop());
	}
}

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "search.h"
#include "sort.h"
#include "mystring.h"

int main(int argc, char *argv[])
{
	if (argc < 2) {
		fprintf(stderr, "Not enough arguments\n");
		fprintf(stderr, "Usage: %s <filename> [search-item]\n", argv[0]);
		return 1;
	}

	if (argc > 3) {
		fprintf(stderr, "Too many arguments\n");
		fprintf(stderr, "Usage: %s <filename> [search-item]\n", argv[0]);
		return 1;
	}

	FILE *f = fopen(argv[1], "r");
	if (!f) {
		perror(argv[1]);
		return 1;
	}

	int nitems = 0;
	String *arr = nullptr;
	char buf[BUFSIZ];
	while (fgets(buf, sizeof(buf), f) != NULL) {
		char *nl = strchr(buf, '\n');
		if (nl) {
			*nl = '\0';
		}
		nitems++;
		auto tmp = new String[nitems];
		for (int i = 0; i < nitems - 1; i++) {
			tmp[i] = arr[i];
		}
		tmp[nitems - 1].setString(buf);
		arr = tmp;
	}

	fclose(f);

	printf("Sorting...\n");
	sort(arr, 0, nitems);
	for (int i = 0; i < nitems; i++) {
		printf("%d. %s\n", i, arr[i].getString());
	}

	if (argv[2]) {
		auto key = String(argv[2]);
		printf("Searching for %s\n", key.getString());
		printf("%d\n", search(key, arr, 0, nitems));
	}
}

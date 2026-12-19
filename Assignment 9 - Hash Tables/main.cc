#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "hashtable.h"

#define QUIT		9
#define SET_ENTRY	1
#define GET_ENTRY	2
#define DEL_ENTRY	3

int quiet = 0;

struct String {
	String(char *s) {
		this->str = new char[strlen(s) + 1];
		strcpy(this->str, s);
	}
	~String() {
		delete[] this->str;
	}
	char *str;
};

String *read_str(const char *prompt)
{
	if (!quiet) {
		printf("%s> ", prompt);
	}
	char buf[BUFSIZ];
	if (fgets(buf, sizeof(buf), stdin) == NULL) {
		exit(1);
	}

	char *nl = strchr(buf, '\n');
	if (nl) {
		*nl = '\0';
	}

	return new String(buf);
}

unsigned int read_int()
{
	char buf[BUFSIZ];
	if (fgets(buf, sizeof(buf), stdin) == NULL) {
		exit(1);
	}
	return (unsigned)atoi(buf);
}

unsigned int menu(void)
{
	if (!quiet) {
		printf("%d. Set an entry\n", SET_ENTRY);
		printf("%d. Get an entry\n", GET_ENTRY);
		printf("%d. Remove an entry\n", DEL_ENTRY);
		printf("\n");
		printf("%d. Quit\n", QUIT);
		printf("Enter selection> ");
	}
	return read_int();
}

int main(int argc, char *argv[])
{
	if (argc > 1 && strcmp(argv[1], "-q") == 0) {
		quiet = 1;
	}

	setbuf(stdout, NULL);	// display prompts without calling fflush()

	auto dict = HashTable<String>(64);
	String *key = nullptr;
	String *value = nullptr;

	for (;;) {
		switch (menu()) {
		case QUIT:
			return 0;

		case SET_ENTRY:
			key = read_str("Key");
			value = read_str("Value");
			dict.set(key->str, value);
			break;

		case GET_ENTRY:
			key = read_str("Key");
			value = dict.get(key->str);
			if (value) {
				printf("%s: %s\n", key->str, value->str);
			} else {
				printf("key '%s' not found\n", key->str);
			}
			break;

		case DEL_ENTRY:
			key = read_str("Key");
			dict.remove(key->str);
			break;
		}
	}

	delete key;
}

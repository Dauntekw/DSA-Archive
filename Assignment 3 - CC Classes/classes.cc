#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "student.h"

#define QUIT		9
#define NEW_STUDENT	1
#define REM_STUDENT	2
#define LIST_STUDENTS	3
#define CHANGE_NAME	4
#define ADD_CREDITS	5

const int MAX_STUDENTS = 8;
int nstudents = 0;
Student *students[MAX_STUDENTS];

unsigned int read_int()
{
	char buf[BUFSIZ];
	if (fgets(buf, sizeof(buf), stdin) == NULL) {
		exit(1);
	}
	return (unsigned)atoi(buf);
}

void list_students()
{
	printf("#. Name             ID            Credits\n");
	for (int i = 0; i < nstudents; i++) {
		printf("%d. %-16s A%-12u %-u\n", i + 1, students[i]->getName(), students[i]->getId(), students[i]->getCredits());
	}
}

int select_student()
{
	list_students();
	int n = 0;
	do {
		printf("Select student (1-%d)> ", nstudents);
		n = read_int();
	} while (n < 1 || n > nstudents);
	return n;
}

void new_student()
{
	if (nstudents == MAX_STUDENTS) {
		printf("Sorry, class is full.\n");
		return;
	}

	printf("Enter student name> ");
	char name[BUFSIZ] = "";
	fgets(name, sizeof(name), stdin);
	/* trim the trailing newline */
	char *end = strchr(name, '\n');
	if (end) {
		*end = '\0';
	}

	printf("Enter student ID> A");
	unsigned int id = read_int();
	
	students[nstudents++] = new Student(name, id, 0);
}

void remove_student()
{
	int n = select_student() - 1;
	delete students[n];
	for (int i = n; i < nstudents; i++) {
		students[i] = students[i + 1];
	}
	students[nstudents--] = nullptr;
}

void change_name()
{
	int n = select_student() - 1;
	printf("Enter new name> ");
	char name[BUFSIZ] = "";
	fgets(name, sizeof(name), stdin);
	/* trim the trailing newline */
	char *end = strchr(name, '\n');
	if (end) {
		*end = '\0';
	}
	students[n]->setName(name);
}

void add_credits()
{
	int n = select_student() - 1;
	printf("Enter number of credits to add> ");
	students[n]->addCredits(read_int());
	printf("%s now has %u credits.\n", students[n]->getName(), students[n]->getCredits());
}

unsigned int menu(void)
{
	printf("%d. Add a student\n", NEW_STUDENT);
	printf("%d. Remove a student\n", REM_STUDENT);
	printf("%d. List students\n", LIST_STUDENTS);
	printf("%d. Change a student's name\n", CHANGE_NAME);
	printf("%d. Add credits\n", ADD_CREDITS);
	printf("\n");
	printf("%d. Quit\n", QUIT);
	printf("Enter selection> ");
	return read_int();
}

int main(void)
{
	setbuf(stdout, NULL);

	for (;;) {
		switch (menu()) {
		case QUIT:
			return 0;

		case NEW_STUDENT:
			new_student();
			break;

		case REM_STUDENT:
			remove_student();
			break;

		case LIST_STUDENTS:
			list_students();
			break;

		case CHANGE_NAME:
			change_name();
			break;

		case ADD_CREDITS:
			add_credits();
			break;
		}
	}
}

#include "student.h"
#include "string.h"

Student::Student(const char *name, unsigned int id, unsigned int credits) {
  setName(name);
  _id = id;
  _credits = credits;
}

Student::~Student() {
  delete[] this->_name;
  //Make extra sure that _name is deleted by assigning null
  this->_name = NULL;
}

const char *Student::getName() {
	return this->_name;
}

void Student::setName(const char *name) {
  //Add 1 to strlen to account for null terminator
  this->_name = new char[strlen(name) + 1];
  strcpy(this->_name, name);
}

unsigned int Student::getId() {
	return this->_id;
}

unsigned int Student::getCredits() {
	return this->_credits;
}

void Student::addCredits(unsigned int n) {
  this->_credits += n;
}
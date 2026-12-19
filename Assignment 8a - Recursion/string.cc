#include <string.h>
#include "mystring.h"

String::String()
{
  this->string = nullptr;
}

String::String(const char *s)
{
	this->setString(s);
}

String::String(const String& that)
{
	this->setString(that.string);
}

String::~String()
{
	if (this->string != nullptr) {
		delete[] this->string;
		this->string = nullptr;
	}
}

char *String::getString()
{
	return this->string;
}

void String::setString(const char *s)
{
	if (this->string != NULL) {
		delete[] this->string;
	}
	this->string = new char[strlen(s) + 1];
	strcpy(this->string, s);
  
}

void String::setString(char *s)
{
	if (this->string != NULL) {
		delete[] this->string;
	}
	this->string = new char[strlen(s) + 1];
	strcpy(this->string, s);
  this->removeEscapeCharacters();
}

bool String::operator<=(const String& other) {
  return (this->compare(other) <= 0);
}

bool String::operator<(const String& other) {
  return (this->compare(other) < 0);
}

bool String::operator>=(const String& other) {
  return (this->compare(other) >= 0);
}

bool String::operator>(const String& other) {
  return (this->compare(other) > 0);
}

bool String::operator==(const String& other) {
  return (this->compare(other) == 0);
}

bool String::operator!=(const String& other) {
  return (this->compare(other) != 0);
}

void String::removeEscapeCharacters() {
  char* nl = strchr(this->string, '\n');
  char *cr = strchr(this->string, '\r');
  if (nl)
    *nl = '\0';
  if (cr)
    *cr = '\0';
}

/*
 * Compare `this` with `that`.
 * Return 0 if they are equal.
 * Return a negative number if `this` is less than `that`.
 * Return a positive number if `this` is greater than `that`.
 */
int String::compare(const String& that)
{
	return strcmp(this->getString(), that.string);
}

/*
 * Swap the contents of `this` and `that`.
 */
void String::swap(String &that)
{
  //Two are identical, do nothing
  if (*this == that)
    return;

  char* temp = new char[strlen(this->getString()) + sizeof(char)];
  strcpy(temp, this->getString());
  this->setString(that.getString());
  that.setString(temp);
  delete[] temp;
  
}

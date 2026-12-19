#ifndef MYSTRING_H
#define MYSTRING_H

class String {
public:
	String();
	String(const char *s);
	String(const String& that);
	~String();

	int compare(const String& that);

  //Didn't like using address of individual array elements, so I switched to reference
	void swap(String &that);

	char *getString();

  //Overload for string literals
	void setString(const char *s);
  void setString(char *s);

  //Wanted to try out operator overloading!
  bool operator<=(const String& other);
  bool operator<(const String& other);
  bool operator>=(const String& other);
  bool operator>(const String& other);
  bool operator==(const String& other);
  bool operator!=(const String& other);

private:
	char *string = nullptr;
  //There was a stupid carriage return that prevented my search from working.
  void removeEscapeCharacters();
};

#endif

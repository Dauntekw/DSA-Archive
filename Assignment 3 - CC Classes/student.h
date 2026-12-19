/*
 * Name: Daunte' Williamson
 * Interface for the Student class
 */

class Student {
public:
	Student(const char *name, unsigned int id, unsigned int credits);
	~Student();
	const char *getName();
	void setName(const char *name);
	unsigned int getId();
	unsigned int getCredits();
	void addCredits(unsigned int n);

private:
  //Underscore in variable name helps distinguish private members
  char *_name;
  unsigned int _id;
  unsigned int _credits;
};

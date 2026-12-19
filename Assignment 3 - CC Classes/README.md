# C++ Classes

This exercise is an introduction to writing classes in C++.
The program in `classes.cc` is a simple, menu-driven interface to working with instances of the `Student` class.
Your task is to implement the `Student` class in `student.h` and `student.cc`.
You will not need to, and indeed should not, modify `classes.cc`.

To compile the program, simply run `make`.
To run it after compilation, run `./classes`.
Hopefully the menu is self-explanatory.
Experiment with all the options to test your implementation of the `Student` class.
Don't forget to save and recompile after making changes to your code!

## The Interface

The header file `student.h` defines the *interface* for the `Student` class.
The interface is the collection of public data and function members of the class.
For historical reasons, the class definition must also include private members.

The header provided to you only defines the public member functions.
You'll need to determine what private data members you need (and private member functions, if any) and add them to the header.
You are free to also add additional public members, but they won't be tested.
Removing or changing any of the public interfaces will cause the program in `classes.cc` to break; don't do that.

## The Implementation

In C and C++, it's common to separate the *implementation*, the actual code for functions, from the interface.
When the implementation is included in the header file, it has to be compiled as part of every file that has it in a `#include` directive.
When the implementation is in a separate file, it only needs to be compiled to an object file (`.o`) once.
For a simple program like this exercise, it doesn't make much of a difference, but the time required for complex projects can grow very quickly.
The implementation for the `Student` class is in `student.cc`.

Note that the provided implementation is just enough for the program to compile, but it doesn't perform anything.
Some of the functions include a `return 0;` statement; this is only so it compiles, and should not be in your final implementation.

Try not to overthink these functions, many can be implemented in one statement (or none!).

Take special care when dealing with strings in this class.
Remember that C-style strings are arrays of `char`, but functions can't take array parameters, only pointers.
Consider how this affects your class when storing strings.

# Questions

Once you have completed your implementation of the `Student` class, answer the following questions (you can answer them by editing this file (`README.md`)):

1. The program in `classes.cc` stores the list of students as an array of pointers to `Student` objects. Why do you think it has that instead of an array of `Student` objects without pointers?

    Storing the pointers allows classes.cc to directly alter the Student objects via dereferencing the stored pointers. Since classes.cc features functionality that needs to regularly update Student objects, having the pointers saved instead of the objects will save a lot of time that would've been spent copying and replacing the Student objects passed to the functions by value or including the reference to each object in the array.

2. If the program in `classes.cc` did use an array of `Student` objects instead of pointers, what would you need to add to the interface and implementation of the `Student` class?

    I don't believe the Student class would need to alter anything. All changes would have to be made to the way classes.cc handles the stored Student objects when attempting to make changes to their class members by adding the reference operator '&' to the function parameter definition when a Student pointer is expected.

3. What might cause one student's name to be reflected in another student? Did you encounter this?

    I would guess either an uncleared input buffer or directly setting a Student object's name to equal the passed char* argument could cause an overlap in student names. I didn't encounter this issue, but am curious to know if I was on the right track for the culprit behind a bug like this.

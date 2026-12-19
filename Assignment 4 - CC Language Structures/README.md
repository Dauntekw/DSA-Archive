# Assignment

## Programming

Choose one of the following:

1. Design and implement a template class.

2. Design and implement at least three classes, where two (or more) inherit from the first.

In either case, include a `main()` function that uses the classes.
If you choose a template, your `main()` needs to create instances of the class with at least two different templated types (e.g. `YourClass<int>` and `YourClass<double>`).
If you choose inheritance, your `main()' needs to show instances of the child classes using both inherited and overridden behavior.

Remember to add only your source code (i.e. `.cc` and possibly `.h` files) to your repository, not compiled binaries or object files (`.o`).

## Questions

Answer the following questions by updating this file (`README.md`):

1. Assuming constructors and destructors run in constant time, what is the time complexity (in Big-O notation) for resizing a dynamic array? Briefly describe your reasoning.

If constructors and destructors run in constant time, then resizing a dynamic array has a time complexity of O(n). Since creating and destroying objects in the array don't cause any other loops to iterate, the initial loop of moving through the current elements to copy them over to the newly resized array scales linearly in time complexity with the amount of elements the old array has.

2. What is the time complexity (in Big-O notation) for accessing element `n` of an array? Again, briefly describe your reasoning.

Since `n` is a known value, then it is has a constant time complexity of O(1) since no loop is required.

3. When might you choose to use a template class instead of inheritance, or vice-versa?

Template classes seem very useful for defining general use data structures that will be used in a myriad of contexts throughout the program. With inheritance, you would be rewriting the same code to accomodate using that data structure with other datatypes.
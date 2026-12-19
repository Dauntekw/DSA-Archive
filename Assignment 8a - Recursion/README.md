# Recursion, Sorting, and Searching

Sorting and searching are two classes of algorithms that lend themselves well to recursion.
In this assignment, implement both the `sort()` and `search()` functions.
The `search()` function should implement a binary search; the `sort()` function can implement any *recursive* sorting algorithm you want (choose quick sort if you have no preference).

These functions are declared as templates so they can be applied to generic classes that implement methods for `compare()` and `swap()`.
There is a `String` class declared in `mystring.h` and defined in `string.cc` which you can use in testing your implementations of `search()` and `sort()`.
You'll need to implement the `String` member functions `compare()` and `swap()` to enable `search()` and `sort()`.
The program `ss`, defined in `main.cc`, demonstrates use of these functions.

The `ss` program takes one or two arguments.
The first argument is the name of a file which contains one string per line.
It reads these into an array, then calls `sort()` to put them in order and prints them with their indices.
If you provide a second argument, it represents a string to search for in the sorted list of strings.
After printing the sorted list, `ss` will print the index returned by `search()` (which should be -1 if the string was not found).

There are two sample data files, `words` and `words.sorted`, for testing.
The strings in `words` are in a random order; they are sorted in `words.sorted`.
Once you've implemented `sort()`, the output based on `words` should match `words.sorted`.
You can also use `words.sorted` as an input file to test `search()` even if you haven't finished `sort()`.

# Questions

Answer the following questions by editing this file (`README.md`).
Don't forget to commit and push those changes!

1. What might you have to change in order for `sort()` and `search()` to not be templates?

You would need to have some way to compare the elements in both sort() and search() for the corresponding data type they would use. Built in types have the luxury of already functioning operators and standard libraries to help with the comparing and swapping, but custom classes will need to implement similar methods to the ones we wrote for String.

2. Is it possible to get correct results using a binary search on data that isn't sorted?

If the data isn't sorted, binary search loses most of its effectiveness since there is no reliable way to direct the flow of each recursive step. It's possible to get a correct result, but it will take much longer to do so and will be up to how the unsorted data is laid out.
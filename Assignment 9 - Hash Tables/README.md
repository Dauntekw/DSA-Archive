# Hash Tables

There is an incomplete hash table in the file `hashtable.h`.
It includes a working constructor and destructor, a complete `Node` struct, and a hashing function.
Your task is to implement the `set()`, `get()`, and `remove()` methods.

- `get()`
This method takes two arguments, and doesn't return a value.
The first is a `char *` that is the key that will be hashed to identify the correct bucket and distinguish individual node within a bucket.
The second parameter is a pointer to whatever type of object is being stored in the hash table.
If there is already a node in the hash table for the given key, update the value.
Otherwise, the `get()` method should create a new node with the given key and value, and place it in the correct bucket.

- `set()`
This method takes one argument, and returns a pointer to whatever type of object is being stored in the hash table.
The argument is a `char *`, the key that is hashed to find the correct bucket and identify a specific node within the bucket.
If a node is found with a matching key, the method should return the associated value.
If no such node is found, the method should return `nullptr`.

- `remove()`
This method takes one argument, and doesn't return a value.
The argument is a `char *`, the key that is hashed to find the right bucket and specific node within that bucket.
If a node is found with the given key, it should be removed from the hash table completely.

## Testing & Tips

There is a program in `main.cc` you can use to test your implementation.
You should not modify `main.cc`, since the autograder depends on the specific formatting of I/O present.
It uses strings for values in the hash table, and has a simple menu interface.
You should not need to modify either `hash()` function, any details of the `Node` struct, constructors, or destructors.
You may find it helpful to implement one or more additional private functions to reduce code duplication (e.g. all three methods need to find an existing node).

# Questions

Answer the following questions by editing `README.md`.

1. Why do you think `get()` and `set()` use pointers to objects rather than references?
We are storing pointers to where the objects are stored in memory rather than the objects themselves, so some major changes would need to be made if we wanted to use object references in these functions.

2. We've mostly spoken of buckets in terms of being linked lists, but they could be implemented as arrays; what might one advantage be of using arrays for buckets?
Arrays have the advantage of being easier to search thanks to the ability to access individual elements at their stored index, so finding elements that had hash collisions could be easier if using a fast search algorithm. Linked lists don't have as many fast searching algorithms comparatively.
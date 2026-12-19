# Linked Lists

Linked lists are a very flexible data structure for containing collections of objects.
When implemented correctly, adding and removing elements from either end of a linked list is an O(1) operation.
It's also possible to insert and remove objects from arbitrary positions in the list in O(1) time, though getting to that position may be an O(n) operation.

## Assignment

The provided code in `linkedlist.h` and `node.h` implement a basic linked list.
Implement the `insertBefore()` and `reverseForEach()` functions.

The `insertBefore()` function should add the `data` parameter into a new `Node` at the index *before* the one given.
For example, `somelist.insertBefore(0, foo)` should insert the data `foo` before the head element, becoming the new head.
This function should execute in O(1) time.

The `reverseForEach()` function should call the provided function on every object in the list, starting at the tail and moving backwards.
This should execute in O(n) time, which will require modifying the linked list to be doubly-linked.
Make sure you update all relevant functions to properly deal with the list being doubly-linked, with particular attention to edge cases.

Feel free to experiment with modifications to `main.cc`.
However, note that the autograder expects it to remain as-is, so you should *NOT* commit any changes to `main.cc`.

### Optional Challenge

The `forEach()` and `reverseForEach()` functions are rather limited, as they universally apply the given function to every object in the list.
There is no way to stop early, such as you might want to do when searching for a particular value.
Without exposing the underlying `Node` structures, add functionality to let users of the `LinkedList` class to control how they access it.
Give the list the concept of a "cursor", pointing at one particular node.
Add the following functions, with the given descriptions and time complexities:

- `T& getData(void)`: Returns the data at the cursor. O(1).
- `void setData(const T& data)`: Sets the data at the cursor. O(1).
- `void setCursor(int index)`: Moves the cursor to the given index. O(n).
- `void rewind(void)`: Move the cursor to the head of the list. O(1).
- `void fastForward(void)`: Move the cursor to the tail of the list. O(1).
- `void next(void)`: Move the cursor to the next element of the list. O(1).
- `void prev(void)`: Move the cursor to the previous element of the list. O(1).
- `void insertBefore(const T& data)`: Insert a new object before the cursor. O(1).
- `void insertAfter(const T& data)`: Insert a new object after the cursor. O(1).

# Questions
1. When would you use a linked list over an array, or vice versa?
  I would use a linked list if I know i'm going to be adding, removing, and shifting elements frequently and don't know exactly how many items I will need during the runtime of the program. Arrays are good when I know I have a fixed amount of items to work with at any given time.

2. Is it possible to write a class with a linked list interface, but using a private array instead of nodes? If so, what would that change for users of the class in terms of time complexity?
  You could definitely make a class that mimics a linked list but internally holds items in an array, but the time complexity of adding and removing items would increase, especially when it comes to adding elements when the array is at capacity. We would lose out on the O(1) nature of appending or inserting nodes in a linked list since we would need to iterate through the list beyond the insertion index to shift all items over to the right, and thats assuming there are empty indicies in the array that can be set. The time complexity would be at O(n) at minimum to replicate the shifting nature of linked lists.
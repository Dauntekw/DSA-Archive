# Stacks, Queues and Deques

Building off the `Deque` we created in class, implement the `Stack` and `Queue` class in `stack.h` and `queue.h`, respectively.

Note that the function bodies provided have (possibly nonsensical) statements just so the programs compile.
Those should be deleted in your actual implementation.

You can test your structures using the provided `stack` and `queue` programs.
Each takes its command-line arguments and adds them to the relevant data structure in the order provided.
Once all arguments are added, they remove each item from the data structure and print it until the structure is empty.

## Optional Challenge - Reverse Polish Notation Calculator

Reverse Polish Notation (RPN) is an alternative format for representating arithmetic operations.
Most people are familiar with infix notation, where the operation is placed between two operands.
For example, the expression "3 + 4" means "add 3 and 4".
RPN uses postfix notation, where the operation comes _after_ the operands.
So in postfix, the concept of adding 3 and 4 is expressed as "3 4 +".

An RPN uses a stack for its operations.
In an infinite loop, an RPN calculator does the following:
- Read from input.
- If the input is numeric, push it on to the stack.
- If the input is an operator:
    - Pop the top two numbers from the stack.
    - Apply the operator to the two numbers (Order matters: "1 2 -" means "subtract 2 from 1").
    - Print the result.
    - Push the result on to the stack.

For the optional challenge, implement an RPN calculator that reads input from the standard input, separated by whitespace, and outputs to the standard output.

# Questions

Answer the following questions by editing this file (README.md).
Don't forget to commit and push your changes!

1. Stacks, queues, and deques can all be implemented using arrays or linked lists. Why might you choose one or the other?

If I see myself needing to add a bunch of items to these collections throughout a program's runtime and don't need to worry about if the items being stored are contiguous with eachother, I would prefer a linked list because of the O(1) resizing functionality. If neither of those are the case, then an array would fit the bill.

2. Suppose you determine that a fixed-size array is the correct strategy for a particular deque implementation. Apart from the array itself, what data members would the deque class need in order to provide full deque functionality?

Instead of needing to shift elements all the time whenever something is removed from either side of the deque, you could replicate the head and tail pointers with int variables with the same name that hold the index of the frontmost and backmost elements still within the bounds of the statically sized array. When adding to them, you would just insert at the next available index until either index 0 and index Size - 1 is filled, and set the head and tail index variables accordingly whenever a change is made.
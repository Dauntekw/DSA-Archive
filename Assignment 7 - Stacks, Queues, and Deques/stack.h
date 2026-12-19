#include "deque.h"
template <typename T>
class Stack {
public:
	void push(const T& data) {
    this->items.pushFront(data);
	}

	T pop() {
		return this->items.popFront();
	}

	T peek() {
		return this->items.peekFront();
	}

	bool isEmpty() {
		return this->items.getSize() <= 0;
	}
private:
  Deque<T> items;
};

#include "deque.h"

template <typename T>
class Queue {
public:
	void enqueue(const T& data) {
    this->items.pushBack(data);
	}

	T dequeue() {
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

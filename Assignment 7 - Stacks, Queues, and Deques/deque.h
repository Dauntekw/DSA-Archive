#include "node.h"

template <typename T>
class Deque {
public:
	void pushFront(const T& data) {
		this->size++;
		auto node = new Node<T>;
		node->data = data;

		this->connectNodes(node, this->front);
		this->front = node;
		if (this->size == 1) {
			this->back = node;
		}
	}

	void pushBack(const T& data) {
		this->size++;
		auto node = new Node<T>;
		node->data = data;

		this->connectNodes(this->back, node);
		this->back = node;
		if (this->size == 1) {
			this->front = node;
		}
	}

	T popFront(void) {
		this->size--;
		auto tmpData = this->front->data;
		auto oldFront = this->front;

		this->front = this->front->next;
		this->connectNodes(nullptr, this->front);
		if (this->size == 0) {
			this->back = nullptr;
		}
	
		delete oldFront;
		return tmpData;
	}

	T popBack(void) {
		this->size--;
		auto tmpData = this->back->data;
		auto oldBack = this->back;

		this->back = this->back->prev;
		this->connectNodes(this->back, nullptr);
		if (this->size == 0) {
			this->front = nullptr;
		}

		delete oldBack;
		return tmpData;
	}

	T peekFront(void) {
		return this->front->data;
	}

	T peekBack(void) {
		return this->back->data;
	}

	int getSize(void) {
		return this->size;
	}

private:
	void connectNodes(Node<T> *left, Node<T> *right) {
		if (left != nullptr) {
			left->next = right;
		}
		if (right != nullptr) {
			right->prev = left;
		}
	}

	int size = 0;
	Node<T> *front = nullptr;
	Node<T> *back = nullptr;
};

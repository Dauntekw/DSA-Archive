#include "node.h"
/*
	Daunte' Williamson
	DSA Linked Lists 10/29/2026
*/
template <typename T>
class LinkedList {
public:
	LinkedList() {
		this->head = nullptr;
		this->tail = nullptr;
		this->size = 0;
	}

	void append(const T& data) {
		this->size++;

		// Create a new node to hold the value.
		auto node = new Node<T>;
		node->data = data;

		// If the list is empty, insert the new
		// node at the head.
		if (this->head == nullptr) {
			this->head = node;
			this->tail = node;
			return;
		}

		// Otherwise, jump to the tail and add there.
		this->connectNodes(tail, node);
		this->tail = node;
	}

	void insertAfter(int index, const T& data) {
		this->size++;
		auto p = this->getNodeAt(index);
		auto node = new Node<T>;
		node->data = data;

		// Connect the new node with the one after the current index
		this->connectNodes(node, p->next);
		// Connect the node at the current index with the new one
		this->connectNodes(p, node);

		if (p == this->tail) {
			this->tail = node;
		}
	}

	// Places data in a new Node *before* the Node at index.
	// Remember to account for edge cases (e.g. index = 0).
	void insertBefore(int index, const T& data) {
		if (index >= this->getSize()) {
			return;
		}
		if (this->getSize() <= 0) {
			this->append(data);
			return;
		}

		auto current = this->getNodeAt(index);
		auto node = new Node<T>;
		node->data = data;

		if (index > 0) {
			auto before = this->getNodeAt(index - 1);
			// Connect the new node to the one at the current index
			this->connectNodes(node, current);
			// Connect the preceding node to the new one
			this->connectNodes(before, node);
		} else if (index <= 0) {
			// Set the prev link of the old head node to the new node
			this->connectNodes(node, this->head);
			this->head = node;
		}

		this->size++;
	}

	void deleteAt(int index) {
		this->size--;

		// If removing the head, make sure to update
		// to the new head.
		if (index == 0) {
			auto tmp = this->head;
			this->head = this->head->next;
			delete tmp;
			if (this->size == 0) {
				this->tail = nullptr;
			}
			return;
		}

		auto prev = this->getNodeAt(index - 1);
		auto del = this->getNodeAt(index);

		// Connect the previous node to the node following the one set to be deleted
		this->connectNodes(prev, del->next);

		delete del;

		// Edge case for tail.
		if (index == this->size) {
			this->tail = prev;
		}
	}

	T& getDataAt(int index) {
		auto p = this->getNodeAt(index);
		return p->data;
	}

	int getSize() {
		return this->size;
	}

	void forEach(void (*fn)(const T&)) {
		auto p = this->head;
		while (p != nullptr) {
			fn(p->data);
			p = p->next;
		}
	}

	// Start at the tail and call fn() on every element.
	// Requires first converting the list to be doubly-linked.
	void reverseForEach(void (*fn)(const T&)) {
		auto p = this->tail;
		while (p != nullptr) {
			fn(p->data);
			p = p->prev;
		}
	}

	// Moves the cursor to the given index
	void setCursor(int index) {
		this->cursor = this->getNodeAt(index);
	}

	// Move the cursor to the head of the list
	void rewind() {
		this->cursor = this->head;
	}

	// Move the cursor to the tail of the list
	void fastForward() {
		this->cursor = this->tail;
	}

	// Move the cursor to the next element of the list
	void next() {
		if (this->cursor->next) {
			// Next node exists, move cursor
			this->cursor = this->cursor->next;
		}
	}

	// Move the cursor to the previous element of the list
	void prev() {
		if (this->cursor->prev) {
			// Previous node exists, move cursor
			this->cursor = this->cursor->prev;
		}
	}

	// Returns the data at the cursor
	T& getData() {
		return this->cursor->data;
	}

	// Sets the data at the cursor
	void setData(const T& data) {
		this->cursor->data = data;
	}

	// Insert a new object before the cursor
	void insertBefore(const T& data) {
		auto node = new Node<T>;
		node->data = data;

		// connect node preceding the cursor to the new node
		this->connectNodes(this->cursor->prev, node);
		// connect the new node to the cursor
		this->connectNodes(node, this->cursor);

		// node doesn't have prev, it must be at the head
		if (!node->prev) {
			this->head = node;
		}
	}

	// Insert a new object after the cursor
	void insertAfter(const T& data) {
		auto node = new Node<T>;
		node->data = data;

		// Connect the new node with the node next to the cursor
		this->connectNodes(node, this->cursor->next);
		// Connect the cursor with the new node
		this->connectNodes(this->cursor, node);

		// new node doesn't have next, must be tail
		if (!node->next) {
			this->tail = node;
		}
	}

private:
	// Note that all Node-related functions are private.
	// The user of LinkedList should never need to directly
	// deal with a Node, or even be aware of their existance.
	Node<T> *getNodeAt(int index) {
		auto p = this->head;
		for (int i = 0; i < index; i++) {
			p = p->next;
		}
		return p;
	}

	// Takes two nodes and connects their next and prev links to each other.
	void connectNodes(Node<T>* left, Node<T>* right) {
		if (left) {
			//left isn't null, can safely assign next
			left->next = right;
		}
		if (right) {
			//right isn't null, can safely assign prev
			right->prev = left;
		}
	}

	Node<T> *cursor;
	Node<T> *head;
	Node<T> *tail;
	int size;
};

template <typename T>
struct Node {
	T data;

	// Set next to NULL by default.
	Node<T> *next = nullptr;
  Node<T> *prev = nullptr;
};

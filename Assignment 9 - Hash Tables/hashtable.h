//Daunté Williamson
#include <string.h>
#include "hash.h"

template <typename T>
class HashTable {
private:
	struct Node {
		Node(const char *key, T *value) {
			this->key = new char[strlen(key) + 1];
			strcpy(this->key, key);
			this->value = value;
		}

		~Node() {
			delete[] this->key;
		}

    bool hasKey(const char* key) {
      return strcmp(this->key, key) == 0;
    }

    //If node has matching key, overwrite its value and return true. Return false if key doesn't match
    bool overwriteValue(const char* key, T* val) {
      if (this->hasKey(key)) {
        this->value = val;
        return true;
      }
      return false;
    }

		char *key;
		T *value;
		Node *prev = nullptr;
		Node *next = nullptr;
	};

public:
	HashTable(int nbuckets) {
		this->nbuckets = nbuckets;
		this->buckets = new Node*[nbuckets];
	}

	~HashTable() {
		for (int i = 0; i < nbuckets; i++) {
			auto p = this->buckets[i];
			while (p) {
				auto next = p->next;
				delete p;
				p = next;
			}
		}
		delete[] this->buckets;
	}

	void set(const char* key, T* value) {
		int index = this->hash(key);
		auto bucket = this->buckets[index];
		auto n = new Node(key, value);
		if (bucket) {
			while (bucket->next != nullptr) {
				if (bucket->overwriteValue(key, value))
					return;

				bucket = bucket->next;
			}
			if (!bucket->overwriteValue(key, value))
        this->connect(bucket, n);

		} else {
			this->buckets[index] = n;
		}
	}


	T* get(const char *key) {
		int index = this->hash(key);
		auto bucket = this->buckets[index];
		
		if (!bucket)
			return nullptr;
		
		while (bucket->next) {
      if (bucket->hasKey(key))
        break;
      bucket = bucket->next;
    }
		return bucket->value;
	}

	void remove(const char *key) {
		int index = this->hash(key);
		auto bucket = this->buckets[index];
		if (!bucket)
			return;
		
		while(bucket->next) {
			auto next = bucket->next;
			if (bucket->hasKey(key)) {
				auto prev = bucket->prev;
				this->connect(prev, next);
        if (next->prev == nullptr) {
          this->buckets[index] = next;
        }
				delete bucket;
				return;
			}
			bucket = next;
		}
		delete bucket;
    //Unsure if this is actually needed
		this->buckets[index] = nullptr;
	}

private:
	int hash(const char *key) {
		return (unsigned int)::hash(reinterpret_cast<const uint8_t*>(key), strlen(key)) % this->nbuckets;
	}

	void connect(Node* left, Node* right) {
		if (left)
			left->next = right;
		if (right)
			right->prev = left;
	}

	int nbuckets;
	Node **buckets;
};
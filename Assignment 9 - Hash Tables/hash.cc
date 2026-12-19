#include "hash.h"

// Unsigned integers are used to avoid unspecified behavior in bit-shifts.
// Returns a 32-bit value, regardless of input size.

uint32_t hash(const uint8_t* key, size_t length) {
  size_t i = 0;
  uint32_t hash = 0;
  while (i != length) { // For each byte of the key.
    hash += key[i++];   // Add that byte.
    hash += hash << 10; // Add the hash to itself times 2^10.
    hash ^= hash >> 6;  // XOR the hash with itself divided by 2^6.
  }
  hash += hash << 3;    // Add the hash to itself times 2^3.
  hash ^= hash >> 11;   // XOR the hash with itself divided by 2^11.
  hash += hash << 15;   // Add the hash to itself times 2^15.
  return hash;
}

// Originally by Bob Jenkins for Dr. Dobb's Journal.

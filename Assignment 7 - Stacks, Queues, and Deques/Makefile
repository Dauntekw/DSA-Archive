CC=clang++
CXX=clang++
CXXFLAGS=-Wall -g
LDFLAGS=-g

all: deque stack queue

deque: deque.cc deque.h node.h
	$(CXX) -o $@ $<

stack: stack.cc stack.h deque.h node.h
	$(CC) -o $@ $<

queue: queue.cc queue.h deque.h node.h
	$(CC) -o $@ $<

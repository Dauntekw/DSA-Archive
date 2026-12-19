CC=clang++
CXX=clang++
CXXFLAGS=-Wall -g

list: main.o
	$(CXX) -g -o $@ *.o

main.o: main.cc linkedlist.h node.h

clean:
	$(RM) -f list *.o

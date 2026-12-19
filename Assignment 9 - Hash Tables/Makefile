CC=clang++
LD=clang++
CXX=clang++
CXXFLAGS=-Wall -g
LDFLAGS=-Wall -g

hash-table: main.o hash.o
	$(LD) -o $@ *.o

hash.o: hash.cc hash.h

main.o: main.cc hashtable.h

clean:
	$(RM) hash-table *.o

CC=clang++
LD=clang++
CXX=clang++
CXXFLAGS=-Wall -g

all: inheritance

inheritance: inheritance.o position.o shape.o

inheritance.o: inheritance.cpp shape.h
position.o: position.cpp position.h
shape.o: shape.cpp shape.h

clean:
	$(RM) -f inheritance *.o
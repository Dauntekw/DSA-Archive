CC=clang++
LD=clang++
CXX=clang++
CXXFLAGS=-Wall -g

all: classes

classes: classes.o student.o

classes.o: classes.cc student.h
student.o: student.cc student.h

clean:
	$(RM) -f classes *.o

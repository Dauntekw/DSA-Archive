CC=clang++
LD=clang++
CXX=clang++
CXXFLAGS=-Wall -g

ss: main.o string.o
	$(CXX) -g -o $@ *.o

main.o: main.cc search.h sort.h mystring.h

string.o: string.cc mystring.h

clean:
	$(RM) -f ss *.o

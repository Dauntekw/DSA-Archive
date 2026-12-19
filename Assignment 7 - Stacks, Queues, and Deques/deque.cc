#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "deque.h"

struct Card {
	enum { Heart, Diamond, Club, Spade } suit;
	int value;
};

void printCard(Card c)
{
	if (c.value == 1) {
		printf("Ace");
	} else if (c.value == 11) {
		printf("Jack");
	} else if (c.value == 12) {
		printf("Queen");
	} else if (c.value == 13) {
		printf("King");
	} else {
		printf("%d", c.value);
	}
	printf(" of ");
	switch (c.suit) {
	case Card::Heart:	printf("Hearts"); break;
	case Card::Diamond:	printf("Diamonds"); break;
	case Card::Club:	printf("Clubs"); break;
	case Card::Spade:	printf("Spades"); break;
	default:	printf("LOLWUT?"); break;
	}
}

int main(void)
{
	srand(time(NULL));
	Deque<Card> deck;

	for (int i = 0; i < 5; i++) {
		Card c;
		switch (rand() % 4) {
		case 0:	c.suit = Card::Heart; break;
		case 1: c.suit = Card::Diamond; break;
		case 2: c.suit = Card::Club; break;
		case 3: c.suit = Card::Spade; break;
		}
		c.value = 1 + rand() % 13;

		printf("Adding ");
		printCard(c);
		if (rand() % 50 > 25) {
			printf(" to front\n");
			deck.pushFront(c);
		} else {
			printf(" to back\n");
			deck.pushBack(c);
		}
	}

	printf("Dealing:\n");

	while (deck.getSize() > 0) {
		auto c = deck.popFront();
		printCard(c);
		printf("\n");
	}
}

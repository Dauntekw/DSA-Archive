#include <math.h>
#include "position.h"

Position::Position() {
  this->set(0, 0);
}
Position::Position(int x, int y) {
  this->set(x, y);
}
Position::Position(Position &other) {
  this->set(other);
}
Position::~Position() {
  //No dynamic memory allocated. Nothing special needed in destructor
}
int Position::getX() {
  return this->x;
}
int Position::getY() {
  return this->y;
}
void Position::setX(int x) {
  this->x = x;
}
void Position::setY(int y) {
  this->y = y;
}
void Position::set(int x, int y) {
  this->setX(x);
  this->setY(y);
}
void Position::set(Position &other) {
  this->set(other.getX(), other.getY());
}
#include "shape.h"

//Shape Class
//BEGIN
Shape::Shape() {
  this->pos = Position();
}
Shape::Shape(int x, int y) {
  this->pos = Position(x, y);
}
Shape::Shape(Position pos) {
  this->pos = Position(pos);
}
Shape::Shape(Shape &other) {
  this->pos = Position(other.getPosition());
}
Shape::~Shape() {
  //No dynamic memory allocated. Nothing special needs to be done here.
}
Position Shape::getPosition() {
  return this->pos;
}
void Shape::setPosition(int x, int y) {
  this->pos.set(x, y);
}
void Shape::setPosition(Position &pos) {
  this->pos.set(pos);
}
void Shape::print() {
  printf(
    "I am a Shape positioned at (%d, %d)\n", 
    this->getPosition().getX(), 
    this->getPosition().getY()
  );
}
//END

//Rectangle Class
//BEGIN
Rectangle::Rectangle() : Shape() {
  this->setSize(0, 0);
}
Rectangle::Rectangle(int x, int y, float width, float height) : Shape(x, y) {
  this->setSize(width, height);
}
Rectangle::Rectangle(Position pos, float width, float height) : Shape(pos) {
  this->setSize(width, height);
}
Rectangle::Rectangle(Rectangle &other) : Shape(other) {
  this->setSize(other.getWidth(), other.getHeight());
}
Rectangle::~Rectangle() {
  //No dynamic memory allocated. Nothing special needs to be done here.
}
float Rectangle::getWidth() {
  return this->width;
}
float Rectangle::getHeight() {
  return this->height;
}
float Rectangle::getArea() {
  return this->width * this->height;
}
void Rectangle::setWidth(float width) {
  this->width = width;
}
void Rectangle::setHeight(float height) {
  this->height = height;
}
void Rectangle::setSize(float width, float height) {
  this->setWidth(width);
  this->setHeight(height);
}
void Rectangle::print() {
  Shape::print();
  printf(
    "I am a Rectangle that has a width of %.2f and a height of %.2f\n", 
    this->getWidth(),
    this->getHeight()
  );
}
//END

//Square Class
//BEGIN
Square::Square() : Rectangle(){}
Square::Square(int x, int y, float size) : Rectangle(x, y, size, size) {
}
Square::Square(Position pos, float size) : Rectangle(pos, size, size) {
}
Square::Square(Square &other) {
  this->setSize(other.getSize());
}
Square::Square(Rectangle &other) {
  this->setSize(other.getArea());
}
Square::~Square() {
  //No dynamic memory allocated. Nothing special needs to be done here.
}
float Square::getSize() {
  return this->size;
}
void Square::setSize(float size) {
  this->size = size;
  Rectangle::setSize(size, size);
}
void Square::print() {
  Rectangle::print();
  printf(
    "Since my sides are equal length, that means i'm a Square with an area of %.2f\n", 
    this->getArea()
  );
}
//END

//Sphere Class
//BEGIN
Sphere::Sphere() : Shape() {
  this->setRadius(0);
}
Sphere::Sphere(int x, int y, float radius) : Shape(x, y) {
  this->setRadius(radius);
}
Sphere::Sphere(Position pos, float radius) : Shape(pos) {
  this->setRadius(radius);
}
Sphere::Sphere(Sphere &other) : Shape(other) {
  this->setRadius(other.getRadius());
}
Sphere::~Sphere() {}
float Sphere::getRadius() {
  return this->radius;
}
void Sphere::setRadius(float radius) {
  this->radius = radius;
}
void Sphere::print() {
  Shape::print();
  printf(
    "I am a Sphere with a radius of %.2f\n", 
    this->getRadius()
  );
}
//END
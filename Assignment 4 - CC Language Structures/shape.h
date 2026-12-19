/*
 * Name: Daunte' Williamson
 * Interface for the Shape base class and Rectangle, Square, and Sphere sub classes
 */
#ifndef SHAPE_H
#define SHAPE_H
#include "position.h"
#include <stdio.h>
class Shape {
public:
  Shape();
  Shape(int x, int y);
  Shape(Position pos);
  Shape(Shape &other);
  ~Shape();
  Position getPosition();
  void setPosition(int x, int y);
  void setPosition(Position &pos);
  virtual void print();
protected:
  Position pos;
};

class Rectangle : public Shape {
public:
  Rectangle();
  Rectangle(int x, int y, float width, float height);
  Rectangle(Position pos, float width, float height);
  Rectangle(Rectangle &other);
  ~Rectangle();
  float getWidth();
  float getHeight();
  float getArea();
  void print();
  virtual void setWidth(float width);
  virtual void setHeight(float height);
  void setSize(float width, float height);
protected:
  float width;
  float height;
};

class Square : public Rectangle {
public:
  Square();
  Square(int x, int y, float size);
  Square(Position pos, float size);
  Square(Square &other);
  Square(Rectangle &other);
  ~Square();
  void print();
  void setSize(float size);
  float getSize();
private:
  float size;
};

class Sphere : public Shape {
public:
  Sphere();
  Sphere(int x, int y, float radius);
  Sphere(Position pos, float radius);
  Sphere(Sphere &other);
  ~Sphere();
  void print();
  float getRadius();
  void setRadius(float radius);
private:
  float radius;
};
#endif
/*
 * Name: Daunte' Williamson
 * C++ Language Structures Inheritance Assignment
 */

#include <stdio.h>
#include "shape.h"

int main()
{
  auto baseShape = Shape(Position(12, 2));
  auto rect = Rectangle(baseShape.getPosition(), 20.f, 30.f);
  auto square = Square(Position(baseShape.getPosition().getX(), 20), 15.f);
  auto sphere = Sphere(0, 2, 8.f);

  rect.setPosition(20, 8);

  printf("--Shape--\n");
  baseShape.print();
  printf("\n");

  printf("--Rectangle--\n");
  rect.print();
  printf("\n");

  printf("--Square--\n");
  square.print();
  printf("\n");
  
  printf("--Sphere--\n");
  sphere.print();

  return 0;
}
/*
 * Name: Daunte' Williamson
 * Interface for the Position class
 */
#ifndef POSITION_H
#define POSITION_H

class Position {
  public:
    Position();
    Position(int x, int y);
    Position(Position &other);
    ~Position();
    int getX();
    int getY();
    void setX(int x);
    void setY(int y);
    void set(int x, int y);
    void set(Position &other);
  private:
    int x;
    int y;
};

#endif
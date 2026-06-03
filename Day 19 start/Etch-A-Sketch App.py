from turtle import Turtle, Screen



pencil = Turtle()

screen = Screen()

def move_forwards():
    pencil.forward(10)

def move_backwards():
    pencil.back(10)

def turn_left():
    pencil.left(10)

def turn_right():
    pencil.right(10)

def anti_clockwise():
    pencil.circle(50, 20)

def clockwise():
    pencil.circle(-50, 20)  # Draw a semicircle (a curve) with radius 50 and 180 degrees

def eraser():
    pencil.clear()
    pencil.penup()
    pencil.home()
    pencil.pendown()

screen.listen()

screen.onkey(move_forwards, "w")
screen.onkey(move_backwards, "s")
screen.onkey(turn_left, "d")
screen.onkey(turn_right, "a")
screen.onkey(anti_clockwise, "q")
screen.onkey(clockwise, "e")
screen.onkey(eraser, "c")





































































































screen.exitonclick()

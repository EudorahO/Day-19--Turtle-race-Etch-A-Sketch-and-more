from turtle import Turtle, Screen

tim = Turtle()

screen = Screen()

def move_forwards():
    tim.forward(10)


screen.listen()
screen.onkey(move_forwards, "space")
"""functions can be used as an input in another function but you only need to type the 
 function name without the parentheses"""
screen.exitonclick()





































































































screen.exitonclick()
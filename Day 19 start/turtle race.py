from turtle import Turtle, Screen
import random


screen = Screen()
screen.setup(500, 400)

is_race_on = False
user_bet =screen.textinput("Make your bet.", ("Which turtle will win the race? \n "
                                             "Enter a colour: ").lower())
colours =  ["red", "orange", "yellow", "green", "blue", "purple"]

red= Turtle()
orange =Turtle()
yellow =Turtle()
green =Turtle()
blue =Turtle()
purple =Turtle()

turtles = [{  "turtle": colours[0] ,"name": red,
             "shape":red.shape("turtle"), "colours":red.color(colours[0]) },
           { "turtle": colours[1] ,"name": orange,
             "shape":orange.shape("turtle"), "colours": orange.color(colours[1]) },
           { "turtle": colours[2] ,"name": yellow,
             "shape":yellow.shape("turtle"), "colours":yellow.color(colours[2]) },
           { "turtle": colours[3] ,"name": green,
             "shape":green.shape("turtle"), "colours":green.color(colours[3]) },
           { "turtle": colours[4] ,"name": blue,
             "shape":blue.shape("turtle"), "colours":blue.color(colours[4]) },
           { "turtle": colours[5] ,"name": purple,
             "shape":purple.shape("turtle"), "colours":purple.color(colours[5]) }]

s = 0
y = -150
for t in turtles:
    current_t = turtles[s]["name"]
    current_t.penup()
    current_t.goto(-230, y=y)
    s += 1
    y += 60

if user_bet:
    is_race_on = True

while is_race_on:
    for t in turtles:
        rand_dis = random.randint(0,10)
        new_pos= t["name"]
        new_pos.forward(rand_dis)

        if new_pos.xcor() >= 230:
            is_race_on = False
            winner = t["turtle"]
            print(f" The winner is {winner.upper()}")
            if user_bet == winner:
                print("You Were Correct!")
            else:
                print("Sorry, better luck next time!")


screen.exitonclick()
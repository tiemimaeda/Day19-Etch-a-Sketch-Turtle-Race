from turtle import Turtle, Screen

ed = Turtle()
screen = Screen()

def move_forward():
    ed.forward(10)

def move_backward():
    ed.backward(10)

def turn_left():
    new_heading = ed.heading() + 10
    ed.setheading(new_heading)

def turn_right():
    new_heading = ed.heading() - 10
    ed.setheading(new_heading)

def clear():
    ed.clear()
    ed.penup()
    ed.home()
    ed.pendown()

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear)
screen.exitonclick()

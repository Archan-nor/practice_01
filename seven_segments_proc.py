import turtle
import time

class Number:
    def __init__(self, turtle_obj, color):
        self.t = turtle_obj
        self.t.speed(0)
        turtle.tracer(0)
        self.t.hideturtle()
        turtle.colormode(255)
        self.t.color(color)
        self.t.penup()
        self.t.pensize(10)

    def move(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.setheading(0)

    def draw(self, digit):
        t = self.t
        self.clear()
        self.move(-50, 100)

        if digit == 0:
            t.pendown(); t.forward(100); t.right(90); t.forward(200); t.right(90); t.forward(100); t.right(90); t.forward(200); t.penup()

        elif digit == 1:
            self.move(50, 100)
            t.pendown(); t.right(90); t.forward(200); t.penup()

        elif digit == 2:
            t.pendown(); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.left(90); t.forward(100); t.left(90); t.forward(100); t.penup()

        elif digit == 3:
            t.pendown(); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.backward(100); t.left(90); t.forward(100); t.right(90); t.forward(100); t.penup()

        elif digit == 4:
            t.pendown(); t.right(90); t.forward(100); t.left(90); t.forward(100); t.left(90); t.forward(200); t.penup()

        elif digit == 5:
            t.pendown(); t.forward(100); t.backward(100); t.right(90); t.forward(100); t.left(90); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.penup()

        elif digit == 6:
            t.pendown(); t.forward(100); t.backward(100); t.right(90); t.forward(100); t.left(90); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.left(90); t.forward(100); t.penup()

        elif digit == 7:
            t.pendown(); t.forward(100); t.backward(100); t.right(90); t.forward(200); t.penup()

        elif digit == 8:
            t.pendown(); t.forward(100); t.right(90); t.forward(200); t.right(90); t.forward(100); t.right(90); t.forward(200); t.backward(100); t.right(90); t.forward(100); t.penup()

        elif digit == 9:
            t.pendown(); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.backward(100); t.left(90); t.forward(100); t.right(90); t.forward(100); t.right(90); t.forward(100); t.penup()

    def clear(self):
        self.t.clear()

    def delay(self, dt):
        time.sleep(dt)


Tom = turtle.Turtle()
tom_color = (255, 0, 0)
tom = Number(Tom, tom_color)

delay_in_seconds = 0.5

while True:
    for i in range(10):
        tom.draw(i)
        tom.delay(delay_in_seconds)
        turtle.update()

turtle.done()
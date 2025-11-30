import turtle
import ball
import random
from ball import Ball
import time
from seven_segments_proc import Number

num_balls = 5
turtle.speed(0)
turtle.tracer(0)
turtle.hideturtle()
canvas_width = turtle.screensize()[0]
canvas_height = turtle.screensize()[1]
print(canvas_width, canvas_height)
ball_radius = 0.05 * canvas_width
turtle.colormode(255)
xpos = []
ypos = []
vx = []
vy = []
ball_color = []


# create random number of balls, num_balls, located at random positions within the canvas; each ball has a random velocity value in the x and y direction and is painted with a random color
for i in range(num_balls):
    xpos.append(random.uniform(-1*canvas_width + ball_radius, canvas_width - ball_radius))
    ypos.append(random.uniform(-1*canvas_height + ball_radius, canvas_height - ball_radius))
    vx.append(10*random.uniform(-1.0, 1.0))
    vy.append(10*random.uniform(-1.0, 1.0))
    ball_color.append((random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))

def draw_border():
    turtle.penup()
    turtle.goto(-canvas_width, -canvas_height)
    turtle.pensize(10)
    turtle.pendown()
    turtle.color((0, 0, 0))
    for i in range(2):
        turtle.forward(2*canvas_width)
        turtle.left(90)
        turtle.forward(2*canvas_height)
        turtle.left(90)

Tom = turtle.Turtle()
tom_color = (255, 0, 0)
tom = Number(Tom, tom_color)
delay_in_seconds = 0.2


dt = 3 # time step
while (True):
    for j in range(10):
        tom.draw(j)
        tom.delay(delay_in_seconds)
        turtle.update()
        turtle.clear()
        draw_border()
        for i in range(num_balls):
            ball = Ball(ball_color[i], ball_radius)
            ball.draw_ball(xpos[i], ypos[i])
            ball.move_ball(i, xpos, ypos, vx, vy, dt)
            ball.update_ball_velocity(i, xpos, ypos, vx, vy, canvas_width, canvas_height, ball_radius)
        turtle.update()

# hold the window; close it by clicking the window close 'x' mark
turtle.done()
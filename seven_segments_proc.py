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

# ------------------------------
        # วาดเลข 0
        if digit == 0:
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(200)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(200)
            t.penup()

        # ------------------------------
        # วาดเลข 1
        elif digit == 1:
            self.move(50, 100)
            t.pendown()
            t.right(90)
            t.forward(200)
            t.penup()

        # ------------------------------
        # วาดเลข 2
        elif digit == 2:
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.penup()

        # ------------------------------
        # วาดเลข 3
        elif digit == 3:
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.backward(100)
            t.left(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.penup()

        # ------------------------------
        # วาดเลข 4
        elif digit == 4:
            t.pendown()
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.left(180)
            t.forward(200)
            t.penup()

        # ------------------------------
        # วาดเลข 5
        elif digit == 5:
            t.pendown()
            t.forward(100)
            t.backward(100)
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.penup()

        # ------------------------------
        # วาดเลข 6
        elif digit == 6:
            # ใช้เลข 5 เป็นพื้นฐาน
            # แต่เพิ่มเส้นตั้งด้านซ้ายตอนล่าง
            # ตัวเลข 5 ก่อน
            t.pendown()
            t.forward(100)
            t.backward(100)
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)

            # เส้นล่างซ้าย
            t.right(90)
            t.forward(100)
            t.penup()

        # ------------------------------
        # วาดเลข 7
        elif digit == 7:
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(200)
            t.penup()

        # ------------------------------
        # วาดเลข 8
        elif digit == 8:
            # ใช้เลข 0 + เส้นกลาง
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(200)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(200)

            # เส้นกลาง
            t.backward(100)
            t.right(90)
            t.forward(100)
            t.penup()

        # ------------------------------
        # วาดเลข 9
        elif digit == 9:
            # ใช้เลข 3 + แก้ทิศทางท้าย
            t.pendown()
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(200)
            t.right(90)
            t.forward(100)
            t.penup()

    def clear(self):
        self.t.clear()

    def delay(self, dt):
        time.sleep(dt)

if __name__ == "__main__":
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
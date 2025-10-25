import turtle

screen = turtle.Screen()
screen.bgcolor("blue")
screen.setup(300, 400)

polygon = turtle.Turtle()
s = 4
l = 70
a = 360 / s

for i in range(s):
    polygon.forward(l)
    polygon.right(a)

turtle.done()

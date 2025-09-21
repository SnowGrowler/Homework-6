import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("green")
screen.title("Equilateral Triangle, Rectangle, and Hexagon")

# Set up the turtle
t = turtle.Turtle()
t.speed('fastest')

# Draws the triangle
def draw_equilateral_triangle(size, color):
    t.penup()
    t.goto(-200, 0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()

# Draws the rectangle
def draw_rectangle(width, height, color):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

# Draws the hexagon
def draw_hexagon(size, color):
    t.penup()
    t.goto(200, 0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(6):
        t.forward(size)
        t.left(60)
    t.end_fill()

# Hide the turtle during drawing
t.hideturtle()

# Draw shapes with different colors
draw_equilateral_triangle(100, "yellow")
draw_rectangle(120, 60, "blue")
draw_hexagon(60, "red")

# Finish
turtle.done()
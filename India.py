import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Indian Flag - Independence Day 🇮🇳")

flag = turtle.Turtle()
flag.speed(0)

def draw_rectangle(color, x, y, width, height):
    flag.penup()
    flag.goto(x, y)
    flag.pendown()
    flag.color(color)
    flag.begin_fill()
    for _ in range(2):
        flag.forward(width)
        flag.right(90)
        flag.forward(height)
        flag.right(90)
    flag.end_fill()

# Flag dimensions
flag_width = 600
stripe_height = 100
start_x = -300
start_y = 150

# Draw stripes
draw_rectangle("orange", start_x, start_y, flag_width, stripe_height)
draw_rectangle("white", start_x, start_y - stripe_height, flag_width, stripe_height)
draw_rectangle("green", start_x, start_y - 2 * stripe_height, flag_width, stripe_height)

# Ashoka Chakra parameters
chakra_radius = 50
chakra_center_x = start_x + flag_width / 2  # center horizontally
chakra_center_y = start_y - stripe_height * 1.5  # center vertically in white stripe

# Draw Chakra
flag.penup()
flag.goto(chakra_center_x, chakra_center_y - chakra_radius)  # move to bottom of circle
flag.pendown()
flag.pencolor("blue")
flag.width(2)
flag.circle(chakra_radius)

# Draw 24 spokes
for i in range(24):
    flag.penup()
    flag.goto(chakra_center_x, chakra_center_y)  # go to center of chakra
    flag.setheading(i * 15)  # 360° / 24 = 15°
    flag.pendown()
    flag.forward(chakra_radius)

flag.hideturtle()
turtle.done()

# Import modules
import turtle
import random
import colorgram

# Set color mode
turtle.colormode(255)

# Create turtle object
crush = turtle.Turtle()
crush.hideturtle()

def draw_painting(image, num_colors, bg_color="white", grid_size=10, dot_size=20, gap_size=50):
    # Extract 10 colors from an image
    colors = colorgram.extract(image, num_colors)

    # Format color data
    palette = []

    for color in range(len(colors)):
        color_tuple = (colors[color].rgb.r, colors[color].rgb.g, colors[color].rgb.b)
        palette.append(color_tuple)

    # Create painting
    turtle.bgcolor(bg_color)
    crush.speed("fastest")

    for y in range(grid_size):
        for x in range(grid_size):
            crush.dot(dot_size, random.choice(palette))
            crush.penup()
            crush.forward(gap_size)
            crush.pendown()

        crush.penup()
        crush.backward(grid_size * gap_size)
        crush.right(90)
        crush.forward(gap_size)
        crush.left(90)
        crush.pendown()

draw_painting("Images/italy.jpeg", 30)
    
screen = turtle.Screen()
screen.exitonclick()

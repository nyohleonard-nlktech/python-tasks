"""Draw colourful spiral artwork with Python's Turtle graphics.

This program requires a desktop graphical environment. It will not run
in a terminal-only server or some online coding environments.
"""


import turtle
from colorsys import hsv_to_rgb


def draw_spiral(turns=75):
    """Draw a spiral using a changing hue from the HSV colour model."""
    screen = turtle.Screen()
    screen.bgcolor("black")

    artist = turtle.Turtle()
    artist.speed(0)
    artist.hideturtle()

    hue = 0.0
    for _ in range(turns):
        # hsv_to_rgb converts hue, saturation and brightness to RGB values.
        artist.color(hsv_to_rgb(hue % 1.0, 1.0, 1.0))
        hue += 0.01

        # Each iteration moves the turtle a little and adds circular curves.
        artist.left(1)
        artist.forward(1)
        for _ in range(2):
            artist.left(2)
            artist.circle(140)

    screen.mainloop()


def main():
    """Start the Turtle drawing."""
    draw_spiral()


if __name__ == "__main__":
    main()

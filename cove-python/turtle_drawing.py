# turtle: draw by moving a pen around. Paints a rainbow spiral, a yellow star and a line of text.
# iOS has no desktop windows, so Cove draws the turtle's path into a picture: when the program
# ends, the picture opens in a new tab. A copy is saved as output/turtle.png.
import turtle
from pathlib import Path

screen = turtle.Screen()
screen.bgcolor("midnightblue")
screen.title("Turtle drawing")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

# A spiral: each line a little longer and a little further round, in rainbow colors.
colors = ["red", "orange", "yellow", "green", "deepskyblue", "violet"]
for step in range(120):
    pen.pencolor(colors[step % len(colors)])
    pen.forward(step * 2)
    pen.left(59)

# A filled star in the top-left corner.
pen.penup()
pen.goto(-270, 280)
pen.pendown()
pen.color("gold", "yellow")
pen.begin_fill()
for _ in range(5):
    pen.forward(80)
    pen.right(144)
pen.end_fill()

# Some text under the drawing.
pen.penup()
pen.goto(0, -270)
pen.color("white")
pen.write("Drawn with turtle in Cove", align="center", font=("Helvetica", 20, "bold"))
pen.hideturtle()

output = Path(__file__).parent / "output"
output.mkdir(exist_ok=True)
screen.save(str(output / "turtle.png"), overwrite=True)
print("Saved", output / "turtle.png")

turtle.done()  # shows the picture

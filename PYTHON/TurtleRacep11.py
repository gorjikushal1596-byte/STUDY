import random
import turtle

# Set up the screen
screen = turtle.Screen()
screen.title("Turtle Race")
screen.setup(width=800, height=600)
screen.bgcolor("lightgreen")

# Track setup
track = turtle.Turtle()
track.hideturtle()
track.penup()
track.goto(-350, -220)
track.pendown()
track.forward(700)
track.penup()
track.goto(-350, 220)
track.pendown()
track.forward(700)

# Finish line
finish_line = turtle.Turtle()
finish_line.hideturtle()
finish_line.penup()
finish_line.goto(300, -220)
finish_line.pendown()
finish_line.setheading(90)
finish_line.forward(440)

# Create turtles
colors = ["red", "blue", "green", "orange"]
turtles = []
for i, color in enumerate(colors):
    racer = turtle.Turtle()
    racer.shape("turtle")
    racer.color(color)
    racer.penup()
    racer.goto(-370, 150 - i * 100)
    racer.pendown()
    turtles.append(racer)

# Ask for bet
valid_colors = ", ".join(colors)
bet = screen.textinput("Make a bet", f"Which turtle will win? Choose: {valid_colors}")

if bet is not None:
    bet = bet.lower().strip()

while bet not in colors:
    if bet is None:
        bet = ""
    bet = screen.textinput("Invalid choice", f"Choose one of: {valid_colors}")
    if bet is not None:
        bet = bet.lower().strip()

# Race loop
winner = None
while winner is None:
    for racer in turtles:
        racer.forward(random.randint(10, 25))
        if racer.xcor() >= 290:
            winner = racer.pencolor()
            break

# Show winner
print(f"The winner is: {winner}")
if winner == bet:
    print("You won the bet!")
else:
    print(f"Sorry, {winner} won. Your bet on {bet} did not win.")

screen.exitonclick()

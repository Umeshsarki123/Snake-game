import turtle
import time
import random
import tkinter.messagebox as msgbox  # For score popup

segments = []
delay = 0.1 
score = 0
paused = False  # Pause flag

# Window setup
wnd = turtle.Screen()
wnd.title("Snake Game")
wnd.bgcolor("green")
wnd.setup(width=600, height=600)
wnd.tracer(0)

# Scoreboard
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0", align="center", font=("Courier", 24, "normal"))

# Update score
def update_score():
    global score
    score += 1
    pen.clear()
    pen.goto(0, 260)
    pen.write(f"Score: {score}", align="center", font=("Courier", 24, "normal"))

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Create new body segment
def Body():
    new_segment = turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape("square")
    new_segment.color("grey")
    new_segment.penup()
    segments.append(new_segment)

# Move body segments
def Body_move():
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

# Snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Collision with food
def food_collision():
    if head.distance(food) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)
        Body()
        update_score()

# Change direction functions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# Move the snake
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

# Border wrapping
def check_border():
    x = head.xcor()
    y = head.ycor()
    if x > 290:
        head.setx(-290)
    elif x < -290:
        head.setx(290)
    if y > 290:
        head.sety(-290)
    elif y < -290:
        head.sety(290)

# Check self collision
def check_self_collision():
    for segment in segments:
        if segment.distance(head) < 20:
            pen.clear()
            pen.goto(0, 0)
            pen.write("GAME OVER", align="center", font=("Courier", 30, "bold"))
            head.direction = "stop"

            # Show popup with final score
            msgbox.showinfo("Game Over", f"Your Final Score: {score}")

            # Close the game window
            wnd.bye()

# Toggle pause/resume
def toggle_pause():
    global paused
    paused = not paused

# Keyboard bindings
wnd.listen()
wnd.onkeypress(go_up, "Up")
wnd.onkeypress(go_down, "Down")
wnd.onkeypress(go_left, "Left")
wnd.onkeypress(go_right, "Right")
wnd.onkeypress(toggle_pause, "space")

# Main game loop
while True:
    wnd.update()
    if not paused:
        food_collision()
        Body_move()
        move()
        check_border()
        check_self_collision()
    time.sleep(delay)

wnd.mainloop()

import random
import turtle

CELL = 20
LIMIT = 280

screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("white")
screen.tracer(0)

writer = turtle.Turtle(visible=False)
writer.penup()

apple = turtle.Turtle("square")
apple.color("red")
apple.penup()

head = turtle.Turtle("square")
head.penup()

segments = []
alive = True
direction = 0
next_direction = 0


def add_segment(x=None, y=None):
  seg = turtle.Turtle("square")
  seg.color("gray")
  seg.penup()
  if x is not None and y is not None:
    seg.goto(x, y)
  else:
    seg.goto(segments[-1].pos() if segments else head.pos())
  segments.append(seg)


for i in range(1, 5):
  add_segment(-CELL * i, 0)


def place_apple():
  while True:
    x = random.randint(-14, 14) * CELL
    y = random.randint(-14, 14) * CELL
    if all(part.distance((x, y)) >= 15 for part in [head, *segments]):
      apple.goto(x, y)
      return


def set_dir(angle):
  global next_direction
  if (angle - direction) % 360 != 180:
    next_direction = angle


def reset_game():
  global alive, direction, next_direction
  if alive:
    return
  alive = True
  direction = 0
  next_direction = 0
  writer.clear()
  head.color("black")
  head.goto(0, 0)
  head.setheading(direction)
  for seg in segments:
    seg.hideturtle()
  segments.clear()
  for i in range(1, 5):
    add_segment(-CELL * i, 0)
  place_apple()
  screen.update()
  tick()


screen.listen()
screen.onkey(lambda: set_dir(90), "w")
screen.onkey(lambda: set_dir(180), "a")
screen.onkey(lambda: set_dir(270), "s")
screen.onkey(lambda: set_dir(0), "d")
screen.onkey(reset_game, "space")

place_apple()


def tick():
  global alive, direction
  if not alive:
    return

  direction = next_direction
  head.setheading(direction)

  for i in range(len(segments) - 1, 0, -1):
    segments[i].goto(segments[i - 1].pos())
  if segments:
    segments[0].goto(head.pos())

  head.forward(CELL)

  hit_wall = abs(head.xcor()) > LIMIT + 5 or abs(head.ycor()) > LIMIT + 5
  hit_body = any(head.distance(seg) < 15 for seg in segments)
  if hit_wall or hit_body:
    alive = False
    head.color("crimson")
    writer.write("Game Over", align="center", font=("Arial", 24, "bold"))
    screen.update()
    return

  if head.distance(apple) < 15:
    add_segment()
    place_apple()

  screen.update()
  screen.ontimer(tick, 120)


tick()
screen.mainloop()

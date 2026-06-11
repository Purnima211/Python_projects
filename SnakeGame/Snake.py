from turtle import Turtle
import time
SNAKE_LENGTH = 3

class Snake:
    def __init__(self):
        self.snake = []
        self.create_snake()

    def create_snake(self):
        for i in range(SNAKE_LENGTH):
            new_segment = Turtle("square")
            new_segment.goto(x=-20 * i, y=0)
            new_segment.color("white")
            new_segment.penup()
            self.snake.append(new_segment)

    def add__segment(self):
        new_segment = Turtle("square")
        new_segment.color("black")
        self.snake.append(new_segment)
        new_segment.penup()
        time.sleep(0.1)
        new_segment.color("white")

    def move_up(self):
        if self.snake[0].heading()!=270:
            self.snake[0].setheading(90)
    def move_down(self):
        if self.snake[0].heading()!=90:
            self.snake[0].setheading(270)
    def move_left(self):
        if self.snake[0].heading()!=0:
            self.snake[0].setheading(180)
    def move_right(self):
        if self.snake[0].heading()!=180:
            self.snake[0].setheading(0)

    def move(self):
        for segment in range(len(self.snake)-1, 0, -1):
            new_x = self.snake[segment - 1].xcor()
            new_y = self.snake[segment - 1].ycor()
            self.snake[segment].goto(new_x, new_y)
        self.snake[0].forward(20)


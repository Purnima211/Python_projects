from turtle import Turtle
PADDLE_LEN = 5

class Paddle:
    def __init__(self):
        self.paddle=[]
        for i in range(PADDLE_LEN):
            new_segment = Turtle("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(x=-20 * i, y=0)
            self.paddle.append(new_segment)
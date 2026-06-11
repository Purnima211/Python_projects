from turtle import Turtle
FONT = ("Courier New",16,"bold")
SCORE = 0

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.goto(0,275)
        self.hideturtle()
        self.show_score()
    
    def show_score(self):
        self.clear()
        self.write(f"SCORE = {SCORE}",False,"center",FONT)

    def increase_score(self):
        global SCORE
        SCORE = SCORE + 1
        self.show_score()

    def game_over_display(self):
        self.penup()
        self.color("white")
        self.goto(0,0)
        self.write("GAME OVER !!!",False,"center",FONT)

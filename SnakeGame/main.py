#Making the snake game using Python's turtle module

from turtle import Turtle, Screen
import time
from Snake import Snake
from food import Food
from scoreboard import Scoreboard
screen = Screen()

screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) 

snake = Snake()
food = Food()
scoreboard = Scoreboard()

#Controlling left right movement
screen.listen()
screen.onkey(snake.move_up, "Up")
screen.onkey(snake.move_down, "Down")
screen.onkey(snake.move_left, "Left")
screen.onkey(snake.move_right, "Right")

IS_GAME_ON = True

while IS_GAME_ON:
    screen.update() 
    time.sleep(0.1)
    snake.move()

    #detect collision with food
    if snake.snake[0].distance(food) <15:
        food.position()
        time.sleep(0.1)
        snake.add__segment()
        scoreboard.increase_score()

    #detect collision which wall
    if snake.snake[0].xcor() > 290 or snake.snake[0].xcor() < -290 or snake.snake[0].ycor() > 290 or snake.snake[0].ycor() < -290:
        scoreboard.game_over_display()
        IS_GAME_ON = False

    #detect collision with tail
    for segment in snake.snake[1:]:
        if snake.snake[0].distance(segment) < 10:
            scoreboard.game_over_display()
            IS_GAME_ON = False
            break

screen.exitonclick()
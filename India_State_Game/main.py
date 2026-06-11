import turtle
import pandas

screen = turtle.Screen()
screen.title("India States Game")
screen.setup(width=700, height=800)
image = "F:/Python/India_State_Game/India_Map.gif"
screen.addshape(image) 
turtle.shape(image)

#reading states data
data = pandas.read_csv("F:/Python/India_State_Game/State_Cordinates.csv")
all_states = data.state.to_list()
guessed_states = []

game_is_on = True

#Getting input from user
while game_is_on:
    answer_state = screen.textinput(title="Guess the State", prompt="What's another state's name?").title()
    for state in all_states:
        if answer_state == state:
            guessed_states.append(state)
            t = turtle.Turtle()
            t.hideturtle()
            t.penup()
            state_data = data[data.state == state]
            t.goto(int(state_data.x), int(state_data.y))
            t.write(state)
    if answer_state == "Exit":
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        screen.textinput(title="States to Learn", prompt=f"You missed {len(missing_states)} states. They are saved in 'states_to_learn.csv'.")
        new_data.to_csv("states_to_learn.csv")
        break
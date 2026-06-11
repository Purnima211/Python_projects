 #Flashcard Application
import tkinter
from PIL import Image, ImageTk       #Importing PIL for image resizing
import pandas

#constants
BACKGROUND_COLOR = "#f9f5ff"
DATA = "SanskritToEnglish.csv"
FONT = ("Ariel", 35, "normal")
FONT_SMALL = ("Ariel", 16, "italic")
FONT_XSMALL = ("Ariel", 10, "bold")
FONT_SANSKRIT = ("Noto Sans Devanagari", 35, "normal")
sanskrit_word = ""
meaning = ""
pronunciation = ""

#data setup
try:
    data = pandas.read_csv(DATA)
except FileNotFoundError:
    raise FileNotFoundError("The file 'words_to_learn.csv' was not found in the 'data' directory.")
else:
    global to_learn
    to_learn = data.to_dict(orient="records")
    original_data = data.to_dict(orient="records")

try:
    sanskrit_word = to_learn[0]["sanskrit_word"]
    meaning = to_learn[0]["meaning"].capitalize()
    pronunciation = to_learn[0]["pronunciation"]
except IndexError:
    raise IndexError("The 'words_to_learn.csv' file is empty. Please add some words to learn.")

#window setup
window = tkinter.Tk()
window.title("FlashCard App")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

#canvas setup
canvas = tkinter.Canvas(width=440, height=290)
card_front_img = tkinter.PhotoImage(file="public/card_front.png")
card_back_img = tkinter.PhotoImage(file="public/card_back.png")
active_card = card_front_img

def card_front():
    global active_card, card_title, card_word, card_pronunciation, sanskrit_word, pronunciation
    active_card = card_front_img
    canvas.create_image(148, 96, image=active_card)
    card_title = canvas.create_text(220, 50, text='"Sanskrit"', font=FONT_SMALL)
    card_word = canvas.create_text(220, 150, text=sanskrit_word, font=FONT_SANSKRIT)
    card_pronunciation = canvas.create_text(220, 180, text=f"({pronunciation})", font=FONT_XSMALL)

def card_back():
    global active_card, card_title, meaning, card_word, card_pronunciation
    active_card = card_back_img
    canvas.create_image(148, 96, image=active_card)
    card_title = canvas.create_text(220, 50, text='"English"', font=FONT_SMALL)
    card_word = canvas.create_text(220, 150, text=meaning, font=FONT)
    card_pronunciation = canvas.create_text(220, 180, text="", font=FONT_XSMALL)

def flip_card(event):
    global active_card
    if(active_card == card_front_img):
        card_back()
    else:
        card_front()
    
canvas.bind("<Button-1>", flip_card)

canvas.create_image(148, 96, image=active_card)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)

card_front()

#Loop through the words
def rotate_card():
    global sanskrit_word, meaning, pronunciation, to_learn
    if to_learn:  #
        sanskrit_word = to_learn[0]["sanskrit_word"]
        meaning = to_learn[0]["meaning"].capitalize()
        pronunciation = to_learn[0]["pronunciation"]
        card_front()
    else:
        canvas.delete("all")
        canvas.create_text(220, 150, text="Congratulations!\nYou've learned all the words.", font=FONT_SMALL, fill="black")
        canvas.unbind("<Button-1>")
        unknown_button.config(state="disabled")
        known_button.config(state="disabled")


def next_card():
    global sanskrit_word, meaning, pronunciation, to_learn
    to_learn.pop(0)
    rotate_card()
    

def known_card():
    global sanskrit_word, meaning, pronunciation, to_learn
    original_data.remove(to_learn[0])
    original_data.append(to_learn[0])
    to_learn.pop(0)
    data = pandas.DataFrame(original_data)
    data.to_csv(DATA, index=False)
    rotate_card()

#buttons setup
cross_img = Image.open("public/cross.png")
cross_img = cross_img.resize((30, 28), Image.LANCZOS)
cross_image = ImageTk.PhotoImage(cross_img)
unknown_button = tkinter.Button(image=cross_image, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)

check_img = Image.open("public/tick.png")
check_img = check_img.resize((30, 28), Image.LANCZOS)
check_image = ImageTk.PhotoImage(check_img)
known_button = tkinter.Button(image=check_image, highlightthickness=0, command=known_card)
known_button.grid(row=1, column=1)

window.mainloop()
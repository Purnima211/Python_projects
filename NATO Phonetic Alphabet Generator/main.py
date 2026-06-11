# NATO Phonetic Alphabet Generator
import tkinter
import pandas

# Constants
DATA_FILE = "Data.csv"
FONT = ("Arial", 16, "bold")
FONT_SMALL = ("Arial", 12)

# Function
def generate():
    user_input = entry.get().upper()
    output_list = [phonetic_dict[letter] for letter in user_input if letter in phonetic_dict]
    output_label.config(text=" ".join(output_list))

# Window setup
window = tkinter.Tk()
window.title("NATO Phonetic Alphabet Generator")
window.minsize(width=300, height=200)
window.config(padx=20, pady=20)

# Importing data
try:
    data = pandas.read_csv(DATA_FILE)
except FileNotFoundError:
    print(f"Error: The file {DATA_FILE} was not found.")
    exit()

phonetic_dict = {row.letter: row.word for (index, row) in data.iterrows()}

# UI Setup
header_label = tkinter.Label(text="NATO Phonetic Alphabet Generator", font=FONT_SMALL)
header_label.grid(column=0, row=0, pady=5)

instruction_label = tkinter.Label(text="Enter a word to get the phonetic alphabet:", font=FONT_SMALL)
instruction_label.grid(column=0, row=1, pady=5)

entry = tkinter.Entry(width=20, font=("Arial", 14))
entry.grid(column=0, row=2, pady=5)

button = tkinter.Button(text="Generate", font=FONT_SMALL, command=generate)
button.grid(column=0, row=3, pady=5)

output_label = tkinter.Label(text="", font=FONT_SMALL, wraplength=280)
output_label.grid(column=0, row=4, pady=10)

window.mainloop()
# TODO 1: Set up the Flashy window with BACKGROUND_COLOR and 50px padding on all sides (keep it open at the bottom).
# TODO 2: Create an 800 x 526 Canvas. Load images/card_front.png with PhotoImage (it's inside the images folder) and put it at the center of the canvas.
# TODO 3: Add two pieces of text on the canvas: "Title" at x=400, y=150 in ("Arial", 40, "italic"), and "Word" at x=400, y=263 in ("Arial", 60, "bold").
# TODO  ind 4: Grid it as 2 columns by 2 rows, with the flash card canvas on the top row spanning both columns.
# TODO 5: Add the ❌ and ✅ buttons under the card, one in each column, using PhotoImage and Button(image=..., highlightthickness=0).
# TODO 6: Import pandas and random. Read data/french_words.csv into a DataFrame.
# TODO 7: Turn the DataFrame into a list of dictionaries with to_dict(orient="records").
# TODO 8: Write next_card() in a new NEW CARD section. Pick a random row and put its French word on the card. What changes a canvas text item?
# TODO 9: Change the title on the card to "French" too.
# TODO 10: Hook next_card to both buttons (parentheses or not?).
# TODO 11: Call next_card() once so the app opens with a real word instead of "Word".
# TODO 12: Turn current_card into a global so the flip can use the same row next_card picked.
# TODO 13: Load card_back.png as a PhotoImage outside any function, and save the canvas image in a variable.
# TODO 14: Write flip_card(). Change the title to "English" and the word to the row's English word, both in white (which parameter sets text color?).
# TODO 15: In flip_card(), swap the card image to card_back.
# TODO 16: Use window.after() to call flip_card after 3000 ms (no time.sleep).
# TODO 17: In next_card(), cancel the old timer, set the front image and black text again, then start a new 3-second timer (hint: after_cancel).
# TODO 18: Write is_known() in a new KNOWN CARD section. Remove current_card from to_learn (which list method?).
# TODO 19: Still in is_known(), turn to_learn back into a DataFrame and save it as data/words_to_learn.csv with no index. Then show the next card.
# TODO 20: Hook the ✅ button to is_known instead of next_card. The ❌ button stays the same.
# TODO 21: At the top, try to read data/words_to_learn.csv. If the file isn't there, read french_words.csv instead (which error happens, and which keywords catch it?).

from tkinter import *
import random
import pandas

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}

# ---- NEW CARD ---- #

try:
    words = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    words = pandas.read_csv("./data/french_words.csv")    
to_learn = words.to_dict(orient="records")

def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_background, image=card_front_img)
    canvas.itemconfig(word_text, text=current_card["French"], fill="black")
    canvas.itemconfig(title_text, text="French", fill="black")
    flip_timer = window.after(3000, flip_card)


# ---- FLIP CARD ---- #

def flip_card():
    canvas.itemconfig(card_background, image=card_back_img)
    canvas.itemconfig(title_text, text="English", fill="white")
    canvas.itemconfig(word_text, text=current_card["English"], fill="white")

# ---- KNOWN CARD ---- #

def is_known():
    to_learn.remove(current_card)
    not_known = pandas.DataFrame(to_learn)
    not_known.to_csv("./data/words_to_learn.csv", index=False)
    next_card()

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR)
flip_timer = window.after(3000, flip_card)

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_front_img = PhotoImage(file="./images/card_front.png")
card_back_img = PhotoImage(file="./images/card_back.png")
card_background = canvas.create_image(400, 263, image=card_front_img)
title_text = canvas.create_text(400, 150, text="", font=("Arial", 40, "italic"))
word_text = canvas.create_text(400, 263, text="", font=("Arial", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

# Buttons

right_image = PhotoImage(file="./images/right.png")
right_button = Button(image=right_image, highlightthickness=0, command=is_known)
right_button.grid(column=1, row=1)

wrong_image = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command=next_card)
wrong_button.grid(column=0, row=1)

next_card()

window.mainloop()

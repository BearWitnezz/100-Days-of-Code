# Day 31 Roadmap: Flashy

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program opens a window titled Flashy with a card on a canvas. It shows a random French word, waits three seconds, then flips to the green back and the English translation. The ❌ button just shows another card. The ✅ button means you know the word: that pair is removed from the list and the remaining words are saved to `data/words_to_learn.csv`. The next time you run the app, it loads that file if it exists, so you only practice words you still need.

`main.py`, `data/french_words.csv`, and the pictures in `images/` are in this folder. The comment banners are the homes for the rest: `NEW CARD`, `FLIP CARD`, `KNOWN CARD`, and `UI SETUP`.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> setup["Window titled Flashy, with padding and the background color"]
    setup --> cardUI["Canvas with the front image and two text items"]
    cardUI --> layout["Grid the card across two columns, with the wrong and right buttons underneath"]
    layout --> loadWords["Try words_to_learn.csv, otherwise french_words.csv, then to_dict records"]
    loadWords --> showFront["Pick a random row, show French on the front, start a 3-second timer"]
    showFront --> waiting["mainloop waits"]
    waiting --> timeUp{"Three seconds up?"}
    timeUp -->|yes| flipBack["Swap to the back image, English title and word, and white text"]
    flipBack --> waiting
    timeUp -->|no| knownAsk{"Right button pressed?"}
    knownAsk -->|yes| removeSave["Remove the current card from the list and save words_to_learn.csv"]
    removeSave --> showFront
    knownAsk -->|no| unknownAsk{"Wrong button pressed?"}
    unknownAsk -->|yes| showFront
    unknownAsk -->|no| waiting
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: The window and the card (Step 1, TODOs 1-5)

1. **Open a Tk window.** The lesson imports tkinter with a star import. Which call builds the window, and which call at the bottom keeps checking for events so the window stays open?
2. **Title it Flashy.** Give it padding of 50 on all sides, and set the background to `BACKGROUND_COLOR`. Which `config` keywords are the horizontal padding, the vertical padding, and the background?
3. **Add an 800 by 526 Canvas** in `UI SETUP` (the same size as the card pictures). Give it the same background color. Which option hides the canvas border line?
4. **Load `images/card_front.png` with `PhotoImage`.** The file is inside the `images` folder, so the path has to include that folder. `file` belongs to `PhotoImage`. What goes wrong if you hand `create_image` the filename string itself?
5. **Center the image on the canvas.** `create_image` takes x and y as the first two numbers, not as `x=` and `y=` keywords. What is half of 800, and what is half of 526? What error do you get if those two numbers are missing or written as keywords?
6. **Add two pieces of text** with `create_text`. The title sits at 400, 150 in `("Arial", 40, "italic")`. The word sits at 400, 263 in `("Arial", 60, "bold")`. Save each item in a variable. For this stage, the placeholder strings can be `"Title"` and `"Word"`.
7. **Grid it as 2 columns by 2 rows.** The canvas goes on the top row and should cover both columns. Which grid option lets a widget cover two columns? What happens to the layout if the canvas only sits in column 0?
8. **Add the ❌ and ✅ buttons** under the card, one in each column, using `PhotoImage` and `Button(image=..., highlightthickness=0)`. `images/wrong.png` is the cross; `images/right.png` is the check. Which row are they on?

Test it: Predict what you see, then run it. Is the window titled Flashy, with 50 pixels of space around a card that has Title and Word on it? Are the two buttons under the card, one on the left and one on the right, with the card spanning the top of both columns?

## Stage 2: A random French word (Step 2, TODOs 6-11)

1. **Import pandas and random.** Read `data/french_words.csv` into a DataFrame. Where should this live so it runs once at startup, not inside the button function?
2. **Turn the DataFrame into a list of dictionaries.** Which `to_dict` option gives one dictionary per row, like `{"French": "partie", "English": "part"}`? What do you get if you leave off that option? Why does the result need to be saved in a variable?
3. **Write `next_card` under `NEW CARD`.** Pick a random row from that list. Which `random` function picks one item from a list? How do you then get the French word out of that dictionary? Keys are case-sensitive. What goes wrong if you put `["French"]` inside the choice call instead of after it?
4. **Put the French word and the title `"French"` on the card.** Which canvas method changes a text item that's already on the canvas? You will need the variables you saved in Stage 1.
5. **Hook `next_card` to both buttons** with `command`. Do you put parentheses after the function name?
6. **Call `next_card()` once** after the UI is built and before `mainloop`, so the app opens with a real word instead of `"Word"`. Why does this call get parentheses when the button `command` does not?

Test it: Predict, then run it. Does the window open with a French title and a French word? Press each button a few times. Does a new random word show up each time?

## Stage 3: Flip the card (Step 3, TODOs 12-17)

1. **Give `current_card` a starting value** (an empty dictionary is fine) outside the functions. In `next_card`, declare it `global` and save the random row there, not only the French string. Why does the flip need the same row `next_card` picked? What happens if you assign `current_card` inside the function without `global`?
2. **Load `images/card_back.png` as a PhotoImage** next to the front image, outside any function. Why will the back of the card fail to show if you create that PhotoImage inside `flip_card`?
3. **Save the canvas image item in a variable**, the same way you saved the two text items: `card_background = canvas.create_image(...)`. You will `itemconfig` this item, not the PhotoImage variable. What goes wrong if you pass `card_front_img` or `card_back_img` as the first argument to `itemconfig`?
4. **Write `flip_card` under `FLIP CARD`.** Change the image to the back, the title to `"English"`, and the word to the current row's English word. Which parameter sets the text color, and what color stands out on the green back?
5. **Schedule the flip with `window.after`**, not `time.sleep()`. The delay is 3000 milliseconds. Leave the parentheses off `flip_card`. What happens if you write `flip_card()` instead? What would `time.sleep(3)` do to the window?
6. **In `next_card`, reset the card to the front** before the new word shows: front image, black text, title `"French"`. Then start a new 3-second timer.
7. **Cancel the old timer first.** Save the `after` id in `flip_timer` (that name also needs `global`). Which window method cancels it? Why would fast button presses flip a brand-new card too soon if you skip this?

Test it: Predict, then run it and wait three seconds. Does the card turn green, with white English text? Press a button, and press again quickly a few times. Does the card stay on the French side until you actually wait three seconds on that new card?

## Stage 4: Save what you know (Step 4, TODOs 18-21)

1. **Write `is_known` under `KNOWN CARD`.** Remove `current_card` from the list of words still to learn. Which list method takes the item you want to drop?
2. **Turn that list back into a DataFrame** and save it as `data/words_to_learn.csv`. Which DataFrame method writes a CSV? What happens on later runs if you leave the index in the file?
3. **Call `next_card` at the end of `is_known`** so a new word appears after you save.
4. **Hook the ✅ button to `is_known`** instead of `next_card`. The ❌ button should still call `next_card`. Parentheses or not?
5. **At the top, try to read `data/words_to_learn.csv` first.** If that file is not there, read `data/french_words.csv` instead. Which error is raised when the file is missing, and which two keywords catch it? After the try/except, turn whichever DataFrame you got into the list of dictionaries so both paths work.
6. **Do you need to create `words_to_learn.csv` in the `except`?** When does that file first appear?

Test it: Predict, then press ✅ a couple of times. Does `data/words_to_learn.csv` show up, and is the word you just marked gone from that file? Close the app and run it again. Do you start from the shorter list instead of the original 100 words? Temporarily rename or move `words_to_learn.csv` and run it once more. Does it fall back to `french_words.csv` without crashing?

## Stage 5: Break it on purpose

Put the program back after each try.

1. **Call `create_text` with `x=400, y=150`** instead of `400, 150`. Predict, then run it. What error do you get? If you then change the working `create_image(400, 263, ...)` to keywords so the two lines "match," does that fix it or break both?
2. **Call `to_dict(orient="records")` and don't save it in a variable.** Predict, then try to pick a random word. What happens to the list?
3. **Write `random.choice(to_learn["French"])`** instead of `random.choice(to_learn)["French"]`. Predict, then run it. What goes wrong?
4. **Pass `card_front_img` to `itemconfig`** instead of `card_background`. Predict, then go to the next card or wait for a flip. What error do you get, and does the text still update?
5. **Create `card_back_img` inside `flip_card`.** Predict, then wait three seconds. Does the back of the card show?
6. **Skip `after_cancel` and press the buttons quickly.** Predict, then try it. Does the card flip before you have had three seconds on the new word?
7. **Save the CSV without `index=False`,** press ✅ a few times, close the app, and run it again. Predict, then open the file. What extra columns showed up?
8. **Delete `words_to_learn.csv` and skip the `except`.** Predict, then run the app for a "first time" start. What error do you get?

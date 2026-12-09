# Day 34 Roadmap: Quizzler

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program is a true/false quiz with a Tkinter window. It fetches 10 questions from the Open Trivia DB, shows one at a time on a canvas, and turns the canvas green or red after each answer. The older text-quiz files (`question_model.py`, `quiz_brain.py`, `main.py`, and the starter list in `data.py`) are the starting point; you add the API call and the UI on top of them.

The files in `quizzler-app-start/` (`data.py`, `main.py`, `question_model.py`, `quiz_brain.py`, `ui.py`, and the images in `images/`) are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> fetch["GET 10 boolean questions from Open Trivia DB and save data['results'] as question_data"]
    fetch --> bank["Build a question bank and a QuizBrain"]
    bank --> ui["Create QuizInterface, passing in the quiz brain"]
    ui --> show["get_next_question: unescape and show the next question"]
    show --> playerclick["Player clicks True or False"]
    playerclick --> check["check_answer returns True or False"]
    check --> flash["give_feedback turns the canvas green or red"]
    flash --> wait["window.after schedules get_next_question in 1 second"]
    wait --> more{"still_has_questions?"}
    more -->|yes| show
    more -->|no| finish["Show an end message and disable both buttons"]
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Fetch the questions (data.py TODOs 1–5)

Import `requests`. Make a parameters dictionary with `"amount"` set to `10` and `"type"` set to `"boolean"` (quoted). GET `https://opentdb.com/api.php` — the endpoint is everything before the `?`, so do not leave a `?` on the URL or type the filters into the path. Pass the dictionary as `params=`, call `raise_for_status()`, and save `data["results"]` as `question_data`. Comment out the old hard-coded list.

Test it: Predict, then run `main.py`. Do 10 questions still appear in the terminal quiz, and do some of them show HTML entities like `&quot;`?

## Stage 2: Unescape the question text (quiz_brain.py TODOs 1–3)

Import `html`. In `next_question`, save the current question's text as `q_text = html.unescape(self.current_question.text)`, and use `q_text` in the `input()` prompt.

Test it: Predict, then run `main.py`. Do quotes and apostrophes look normal in the questions?

## Stage 3: Return the question and a True/False result (quiz_brain.py TODOs 4–5)

The UI will ask for the next question and then check the player's answer, so `next_question` should comment out the `input` and `check_answer` lines and `return` the question string instead. Change `check_answer` so it returns `True` or `False` (and still adds to the score when the guess is right) instead of only printing "You got it right/wrong".

Test it: Predict, then call `check_answer` with a known right and wrong string in a short print test. Do you get `True` and `False` back?

## Stage 4: Build the window (ui.py TODOs 1–8)

Create a `QuizInterface` class. Inside `__init__`, make `self.window`, title it "Quizzler", and give it 20 padding and the `THEME_COLOR` background. Add a "Score: 0" label in white at row 0, column 1. Make a 300x250 white canvas with placeholder question text in the middle (Arial 20 italic, `THEME_COLOR`). Canvas item position is the first two numbers: `create_text(150, 125, ...)`, not `x=` / `y=`. Grid the canvas at row 1 with `columnspan=2` and 50 padding above and below. Make True and False buttons from the images, with no border, side by side in row 2. Save each `PhotoImage` on `self` so it does not get garbage-collected. Call `self.window.mainloop()` last in `__init__` — code after `mainloop()` does not run until the window closes.

Test it: Predict, then run a file that only creates `QuizInterface()`. Does the window open with a score label, a white canvas, and both buttons visible?

## Stage 5: Pass in the quiz brain and show a question (main.py TODOs 1–3, ui.py TODOs 9–12)

In `main.py`, import `QuizInterface`, comment out the `while` loop so it does not fight `mainloop`, and pass the brain in: `quiz_ui = QuizInterface(quiz)`. In the UI, `__init__` should take `quiz_brain: QuizBrain`, save it as `self.quiz`, and call `get_next_question()` before `mainloop`. `get_next_question` should get the question from `self.quiz.next_question()` and `itemconfig` it onto the canvas text. Set the text `width` to 280 so the question wraps with a little breathing room. Type hints like `quiz_brain: QuizBrain` document the type; they are not enforced at runtime.

Test it: Predict, then run `main.py`. Does the first question appear on the canvas, wrapped if it is long, instead of the placeholder?

## Stage 6: Hook up the buttons (ui.py TODOs 13–16)

Write `true_pressed` and `false_pressed` so they send `"True"` or `"False"` to `self.quiz.check_answer` and pass that result into a new `give_feedback` method. Hook each method up with `command=self.true_pressed` (no parentheses). Pass `is_right` (the boolean `check_answer` returned), not `self.true_pressed` — the method itself is always truthy.

Test it: Predict, then click both buttons. Does `check_answer` run, and does the score go up only on a correct click?

## Stage 7: Feedback and a 1-second delay (ui.py TODOs 17–19)

In `give_feedback`, turn the canvas green if `is_right` is True and red if it is False, using `self.canvas.config(bg=...)`, not `itemconfig(bg=...)`. Then schedule the next question with `self.window.after(1000, self.get_next_question)` — no parentheses on the function. `after` does not wait; the next line runs immediately, so do not reset the canvas to white on the next line or the flash will vanish. Put `self.canvas.config(bg="white")` and the score-label update at the start of `get_next_question`.

Test it: Predict, then answer a question. Does the canvas stay green or red for about a second, then go back to white with a new question and an updated score?

## Stage 8: End of the quiz (ui.py TODO 20)

In `get_next_question`, if `self.quiz.still_has_questions()` is False, show an end message on the canvas, update the score label one last time, and disable both buttons with `state="disabled"` so the player cannot keep scoring.

Test it: Predict, then play through all 10 questions. Does the end message appear, is the final score visible, and do further clicks do nothing?

## Concepts used

- `requests.get` with a `params` dictionary; the endpoint is the URL before the `?`
- `data["results"]` as the list of questions
- `html.unescape()` for HTML entities in API text
- A Tkinter UI built as a class: widgets in `__init__`, `mainloop()` last
- Canvas item coordinates as the first two arguments, `columnspan`, and text `width` for wrapping
- Keeping `PhotoImage` objects on `self`
- Passing a `QuizBrain` instance into the UI, and type hints that are not enforced at runtime
- `command=method` with no parentheses
- `check_answer` returning `True`/`False` for `give_feedback`
- `canvas.config(bg=...)` vs `itemconfig` for the canvas background
- `window.after(1000, fn)` schedules a call and does not pause
- `still_has_questions()` and `state="disabled"` at the end of the quiz

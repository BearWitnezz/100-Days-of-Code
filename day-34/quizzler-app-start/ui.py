# TODO 1: Import everything from tkinter
# TODO 2: Create a QuizInterface class with an __init__
# TODO 3: Inside __init__, make self.window, title it "Quizzler", give it 20 padding on all sides and the THEME_COLOR background
# TODO 4: Make a score label that says "Score: 0" in white text on THEME_COLOR, at row 0, column 1
# TODO 5: Make a 300x250 white canvas with placeholder question text in the middle, Arial 20 italic, colored THEME_COLOR
# TODO 6: Grid the canvas at row 1, spanning both columns, with 50 padding above and below
# TODO 7: Make a true button and a false button using the images, with no border, side by side in row 2
# TODO 8: Start the mainloop at the end of __init__
# TODO 9: Make __init__ take a quiz_brain parameter with the QuizBrain type hint, and save it as self.quiz
# TODO 10: Make a get_next_question method that gets the question from self.quiz and itemconfigs it onto your question text
# TODO 11: Call get_next_question in __init__, before the mainloop
# TODO 12: Change the text width to 280 so it has a little breathing room
# TODO 13: Make a true_pressed method that sends "True" to the quiz brain's check_answer
# TODO 14: Make a false_pressed method that does the same with "False"
# TODO 15: Hook each method up to its button with command (no parentheses)
# TODO 16: In true_pressed and false_pressed, pass check_answer's result into a new give_feedback method
# TODO 17: Make give_feedback turn the canvas green if right, red if wrong
# TODO 18: After 1000 ms, go to the next question (hint: window.after, no parentheses)
# TODO 19: In get_next_question, set the canvas back to white and update the score label
# TODO 20: When there are no questions left, show an end message and disable both buttons

from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain

        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, background=THEME_COLOR)

        self.score_label = Label(text=f"Score: 0", fg="white", bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1)

        self.canvas = Canvas(width=300, height=250, bg="white")
        self.question_text = self.canvas.create_text(150, 125, text="PLACEHOLDER", width=280, font=("Arial", 20, "italic"), fill=THEME_COLOR)
        self.canvas.grid(pady=50, row=1, column=0, columnspan=2)

        self.true_img = PhotoImage(file="./images/true.png")
        self.true_button = Button(image=self.true_img, highlightthickness=0, command=self.true_pressed)
        self.true_button.grid(row=2, column=0)

        self.false_img = PhotoImage(file="./images/false.png")
        self.false_button = Button(image=self.false_img, highlightthickness=0, command=self.false_pressed)
        self.false_button.grid(row=2, column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.score_label.config(text=f"Score: {self.quiz.score}")
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz!")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
        

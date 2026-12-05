# TODO 1: Import the html module
# TODO 2: In next_question, save the current question's text as q_text, unescaped with html.unescape()
# TODO 3: Use q_text inside the input() prompt instead of the raw text
# TODO 4: In next_question, comment out the input and check_answer lines, and return the question string instead
# TODO 5: In check_answer, return True or False instead of printing "You got it right/wrong"

import html

class QuizBrain:

    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1
        q_text = html.unescape(self.current_question.text)
        return f"Q.{self.question_number}: {q_text}"
        # user_answer = input(f"Q.{self.question_number}: {q_text} (True/False): ")
        # self.check_answer(user_answer)

    def check_answer(self, user_answer):
        correct_answer = self.current_question.answer
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
        else:
            return False

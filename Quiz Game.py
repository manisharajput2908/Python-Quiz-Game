import tkinter as tk
from tkinter import messagebox
import random

# Quiz Questions 
quiz_data = [
     {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pt", ".py", ".python", ".pyt"],
        "answer": ".py"
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": ["echo()", "display()", "print()", "show()"],
        "answer": "print()"
    },
    {
        "question": "Which function is used to take user input in Python?",
        "options": ["scan()", "input()", "read()", "get()"],
        "answer": "input()"
    },
    {
        "question": "Which data type is used to store text in Python?",
        "options": ["int", "str", "float", "bool"],
        "answer": "str"
    },
    {
        "question": "What is the result type of 5 / 2 in Python?",
        "options": ["int", "float", "str", "bool"],
        "answer": "float"
    },
    {
        "question": "Which keyword is used for a conditional statement in Python?",
        "options": ["if", "for", "while", "def"],
        "answer": "if"
    },
    {
        "question": "Which loop is used to iterate over a sequence in Python?",
        "options": ["repeat", "loop", "for", "iterate"],
        "answer": "for"
    },
    {
        "question": "Which data type stores True or False values?",
        "options": ["bool", "str", "int", "list"],
        "answer": "bool"
    }
]

random.shuffle(quiz_data)

# ---------------- Functions ----------------

def show_question():
    question_label.config(text=quiz_data[current]["question"])

    for i in range(4):
        option_buttons[i].config(
            text=quiz_data[current]["options"][i],
            state="normal",
            bg="lightblue"
        )

    result_label.config(text="")


def check_answer(index):
    global score

    selected = option_buttons[index]["text"]
    correct = quiz_data[current]["answer"]

    if selected == correct:
        score += 1
        result_label.config(text="Correct Answer!", fg="green")
    else:
        result_label.config(text=f"Wrong! Answer: {correct}", fg="red")

    for btn in option_buttons:
        btn.config(state="disabled")

    next_button.config(state="normal")


def next_question():
    global current

    current += 1

    if current < len(quiz_data):
        show_question()
        next_button.config(state="disabled")
    else:
        messagebox.showinfo(
            "Quiz Finished",
            f"Your Score: {score}/{len(quiz_data)}"
        )
        root.destroy()


# Main Window 

root = tk.Tk()
root.title("Simple Quiz App")
root.geometry("500x400")
root.config(bg="white")

current = 0
score = 0
option_buttons = []

# Widgets 

question_label = tk.Label(
    root,
    text="Question",
    font=("Arial", 16, "bold"),
    wraplength=450,
    bg="white"
)
question_label.pack(pady=20)

for i in range(4):
    btn = tk.Button(
        root,
        width=25,
        font=("Arial", 12),
        bg="lightblue",
        command=lambda i=i: check_answer(i)
    )
    btn.pack(pady=5)
    option_buttons.append(btn)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="white"
)
result_label.pack(pady=10)

next_button = tk.Button(
    root,
    text="Next",
    font=("Arial", 12, "bold"),
    command=next_question,
    state="disabled",
    bg="orange"
)
next_button.pack(pady=20)


#  Start Quiz 

show_question()

root.mainloop()

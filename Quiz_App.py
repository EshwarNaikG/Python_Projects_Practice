import tkinter as tk

questions = [
    ("Python is?", ["Language", "Car", "Fruit"], 0),
    ("2 + 2 = ?", ["3", "4", "5"], 1),
]

q_index = 0
score = 0

def check_answer(choice):
    global q_index, score

    if choice == questions[q_index][2]:
        score += 1

    q_index += 1

    if q_index < len(questions):
        load_question()
    else:
        question_label.config(text=f"Score: {score}/{len(questions)}")
        for btn in buttons:
            btn.pack_forget()

def load_question():
    question_label.config(text=questions[q_index][0])
    for i, option in enumerate(questions[q_index][1]):
        buttons[i].config(text=option)

root = tk.Tk()
root.title("Quiz App")

question_label = tk.Label(root, font=("Arial", 14))
question_label.pack(pady=20)

buttons = []
for i in range(3):
    btn = tk.Button(root, width=20, command=lambda i=i: check_answer(i))
    btn.pack(pady=5)
    buttons.append(btn)

load_question()
root.mainloop()
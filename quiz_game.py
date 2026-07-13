import tkinter as tk
from tkinter import messagebox

# ---------------------- Questions ---------------------- #

questions = [
    {
        "type": "single",
        "question": "1. Which language is used for Artificial Intelligence?",
        "options": ["Python", "HTML", "CSS", "Excel"],
        "answer": "Python"
    },

    {
        "type": "multi",
        "question": "2. Select Programming Languages:",
        "options": ["Python", "Java", "HTML", "C++"],
        "answer": ["Python", "Java", "C++"]
    },

    {
        "type": "fill",
        "question": "3. Who is known as the Father of Computers?",
        "answer": "Charles Babbage"
    },

    {
        "type": "single",
        "question": "4. Which company developed Windows?",
        "options": ["Apple", "Microsoft", "Google", "IBM"],
        "answer": "Microsoft"
    },

    {
        "type": "multi",
        "question": "5. Select Operating Systems:",
        "options": ["Windows", "Linux", "Oracle", "macOS"],
        "answer": ["Windows", "Linux", "macOS"]
    },

    {
        "type": "fill",
        "question": "6. CPU stands for __________",
        "answer": "Central Processing Unit"
    }
]

# ---------------------- Variables ---------------------- #

current_question = 0
score = 0

root = tk.Tk()
root.title("Quiz Game Application")
root.geometry("700x500")
root.config(bg="#f2f2f2")

title = tk.Label(root,
                 text="Interactive Quiz Game",
                 font=("Arial",20,"bold"),
                 bg="#4CAF50",
                 fg="white",
                 pady=10)

title.pack(fill="x")

question_label = tk.Label(root,
                          text="",
                          font=("Arial",16),
                          wraplength=650,
                          bg="#f2f2f2",
                          justify="left")
question_label.pack(pady=20)

frame = tk.Frame(root,bg="#f2f2f2")
frame.pack()

next_btn = tk.Button(root,
                     text="Next",
                     font=("Arial",14),
                     bg="#2196F3",
                     fg="white",
                     width=10)

# Variables
radio_var = tk.StringVar()
check_vars = []
entry = None

# ---------------------- Functions ---------------------- #

def clear_frame():
    global check_vars

    for widget in frame.winfo_children():
        widget.destroy()

    check_vars=[]

def load_question():
    global radio_var, entry

    clear_frame()

    q = questions[current_question]

    question_label.config(text=q["question"])

    if q["type"]=="single":

        radio_var.set("")

        for option in q["options"]:
            rb = tk.Radiobutton(frame,
                                text=option,
                                variable=radio_var,
                                value=option,
                                font=("Arial",14),
                                bg="#f2f2f2")
            rb.pack(anchor="w")

    elif q["type"]=="multi":

        for option in q["options"]:
            var=tk.IntVar()

            cb=tk.Checkbutton(frame,
                              text=option,
                              variable=var,
                              font=("Arial",14),
                              bg="#f2f2f2")

            cb.pack(anchor="w")

            check_vars.append((var,option))

    elif q["type"]=="fill":

        entry=tk.Entry(frame,font=("Arial",16),width=30)

        entry.pack()

    next_btn.pack(pady=20)

def next_question():
    global current_question
    global score

    q=questions[current_question]

    correct=False

    if q["type"]=="single":

        if radio_var.get()==q["answer"]:
            correct=True

    elif q["type"]=="multi":

        selected=[]

        for var,opt in check_vars:
            if var.get()==1:
                selected.append(opt)

        if sorted(selected)==sorted(q["answer"]):
            correct=True

    elif q["type"]=="fill":

        if entry.get().strip().lower()==q["answer"].lower():
            correct=True

    if correct:
        score+=1

    current_question+=1

    if current_question<len(questions):
        load_question()
    else:
        show_result()

def show_result():

    percentage=(score/len(questions))*100

    if percentage>=80:
        remark="Excellent!"
    elif percentage>=60:
        remark="Very Good!"
    elif percentage>=40:
        remark="Good!"
    else:
        remark="Keep Practicing."

    messagebox.showinfo(
        "Quiz Completed",
        f"Quiz Finished!\n\n"
        f"Score : {score}/{len(questions)}\n"
        f"Percentage : {percentage:.1f}%\n\n"
        f"{remark}"
    )

    root.destroy()

next_btn.config(command=next_question)

load_question()

root.mainloop()
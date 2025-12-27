import tkinter as tk
import random

root = tk.Tk()
root.title("RPS")

def play(user):
    comp = random.choice(["Rock", "Paper", "Scissors"])

    if user == comp:
        result = "Tie"
    elif (user == "Rock" and comp == "Scissors") or \
         (user == "Paper" and comp == "Rock") or \
         (user == "Scissors" and comp == "Paper"):
        result = "You Win"
    else:
        result = "Computer Wins"

    label.config(text="You: " + user + "\nComputer: " + comp + "\n" + result)

tk.Button(root, text="Rock", command=lambda: play("Rock")).pack()
tk.Button(root, text="Paper", command=lambda: play("Paper")).pack()
tk.Button(root, text="Scissors", command=lambda: play("Scissors")).pack()

label = tk.Label(root, text="")
label.pack()

root.mainloop()

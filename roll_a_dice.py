import tkinter as tk
from tkinter import ttk
import random

window = tk.Tk()
window.geometry("400x400")
window.config(bg = "white")
window.title("Roll a Dice")

number = 0

def roll_dice():
    global number
    number = random.randint(1,6)
    number_label.config(text = number)
    if number == 6:
        number_label.config(fg = "red")
    else:
        number_label.config(fg = "black")

number_label = tk.Label(window, text = number, bg = "white", fg = "black")
number_label.pack(pady = 10)

roll_button = tk.Button(window, text = "Roll Dice", bg = "white", fg = "black", bd = 3, relief = tk.GROOVE, command = roll_dice)
roll_button.pack(pady = 10)


window.mainloop()
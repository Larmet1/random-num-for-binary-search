import tkinter as tk
from tkinter import messagebox
from random import randint

random_number = 0
count = 0
max_number = 0

def start_game():
    global random_number, count, max_number
    try:
        max_number = int(entry_max.get())
        if max_number < 1:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Помилка", "Введіть ціле число більше 0!")
        return

    random_number = randint(1, max_number)
    count = 0
    entry_guess.config(state="normal")
    btn_check.config(state="normal")
    label_result.config(text=f"Гра почалася! Вгадайте число від 1 до {max_number}")
    btn_start.config(state="disabled")

def check_number():
    global count
    try:
        number = int(entry_guess.get())
    except ValueError:
        messagebox.showwarning("Помилка", "Введіть ціле число!")
        return

    if not (1 <= number <= max_number):
        messagebox.showwarning("Помилка", f"Введіть число від 1 до {max_number}")
        return

    count += 1

    if number > random_number:
        label_result.config(text="Ваше число більше за рандомне число")
    elif number < random_number:
        label_result.config(text="Ваше число менше за рандомне число")
    else:
        messagebox.showinfo("Вітаю!", f"Правильне число: {random_number}\nКількість спроб: {count}")
        window.destroy()

# Вікно
window = tk.Tk()
window.title("Гра: Вгадай число")
window.geometry("400x250")

# Поле для максимального числа
tk.Label(window, text="Введіть максимальне число:").pack(pady=5)
entry_max = tk.Entry(window)
entry_max.pack(pady=5)
btn_start = tk.Button(window, text="Почати гру", command=start_game)
btn_start.pack(pady=5)

# Поле для введення спроб
tk.Label(window, text="Введіть своє число:").pack(pady=5)
entry_guess = tk.Entry(window, state="disabled")
entry_guess.pack(pady=5)
btn_check = tk.Button(window, text="Перевірити", state="disabled", command=check_number)
btn_check.pack(pady=5)

# Мітка результату
label_result = tk.Label(window, text="")
label_result.pack(pady=10)

window.mainloop()

import tkinter as tk
import random

window = tk.Tk()
window.title('Random project')
window.geometry('800x600')
window.resizable(width=False, height=False)
window.config(background='black')

def click():
    text_label.config(text='Кнопка нажата!')

def reset_text():
    text_label.config(text='Текст')
    print('Сброс')

def randomizer():
    number = random.randint(1, 200)
    color = random.choice(['black', 'white', 'blue', 'red', 'yellow', 'green', 'purple'])
    text_label.config(text=number)
    window.config(background=color)
    print(number, color)

text_label = tk.Label(window, text='Текст', font = ('Arial', 26))
text_label.pack(padx=26, pady=26)

button1 = tk.Button(window, text="Нажать", command=click)
button1.pack()

button2 = tk.Button(window, text='Сброс', command=reset_text)
button2.pack()

button3 = tk.Button(window, text='Рандомайзер', command=randomizer)
button3.pack()

window.mainloop()

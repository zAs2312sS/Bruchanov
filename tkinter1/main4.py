import tkinter as tk

window = tk.Tk()
window.title('AI CLUB')
window.config(background='black')
window.geometry('500x750')
window.resizable(width=False, height=False)

title = tk.Label(window, text='AI CLUB',
                font=('Arial', 30, 'bold'),
                foreground='blue',
                background='black')
title.pack(pady=10)

subtitle = tk.Label(window, text='Анкета участника',
                    font=('Arial', 18),
                    foreground='white',
                    background='black')
subtitle.pack(pady=10)

name_label = tk.Label(window, text='Ваше имя',
                    font=('Arial', 14),
                    foreground='white',
                    background='black')
name_label.pack(pady=10)

name_entry = tk.Entry(window, width=40)
name_entry.pack(pady=5)

age_label = tk.Label(window, text='Ваш возраст',
                    font=('Arial', 14),
                    foreground='white',
                    background='black')
age_label.pack(pady=10)

age_entry = tk.Entry(window, width=40)
age_entry.pack(pady=5)

area_label = tk.Label(window, text='Интересующая область ИИ',
                    font=('Arial', 14),
                    foreground='white',
                    background='black')
area_label.pack(pady=10)

area_entry = tk.Entry(window, width=40)
area_entry.pack(pady=5)

result_label = tk.Label(window, text='Заполните анкету',
                        font=('Arial', 12),
                        foreground='white',
                        background='black')
result_label.pack(pady=20)

def send():
    name = name_entry.get()
    age = age_entry.get()
    area = area_entry.get()
    if name == '' or age == '' or area == '':
        result_label.config(text='Заполните все поля!')
    else:
        result_label.config(text="Анкета принята!")

def clear():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    area_entry.delete(0, tk.END)
    result_label.config(text='Заполните анкету')

send_button = tk.Button(window, text='ОТПРАВИТЬ АНКЕТУ',
                        command=send,
                        background='blue',
                        foreground='white')
send_button.pack(pady=10)

clear_button = tk.Button(window, text='Очистить поля',
                        command=clear)
clear_button.pack(pady=5)

window.mainloop()

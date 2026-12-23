import tkinter as tk
import funkcii


window = tk.Tk()
window.title("Электронный дневник")
window.geometry("500x700")
window.resizable(False, False)
window.configure(bg="white")


tasks = []


title = tk.Label(window,
                text="ЭЛЕКТРОННЫЙ ДНЕВНИК",
                font=("Arial", 22, "bold"),
                bg="navy",
                fg="white",
                pady=18)


title.pack()


welcome_label = tk.Label(window,
                        text="Планируй свои задания легко!",
                        font=("Arial", 12),
                        bg="white",
                        fg="navy")


welcome_label.pack(pady=12)


subject_label = tk.Label(window,
                        text="Предмет",
                        font=("Arial", 12, "bold"),
                        bg="white",
                        fg="navy")


subject_label.pack(pady=4)


subject_entry = tk.Entry(window,
                        font=("Arial", 12),
                        width=30)


subject_entry.pack(pady=5)


task_label = tk.Label(window,
                        text="Задание",
                        font=("Arial", 12, "bold"),
                        bg="white",
                        fg="navy")


task_label.pack(pady=4)


task_entry = tk.Entry(window,
                        font=("Arial", 12),
                        width=30)


task_entry.pack(pady=5)


date_label = tk.Label(window,
                        text="Срок выполнения",
                        font=("Arial", 12, "bold"),
                        bg="white",
                        fg="navy")


date_label.pack(pady=4)


date_entry = tk.Entry(window,
                        font=("Arial", 12),
                        width=30)


date_entry.pack(pady=5)


number_label = tk.Label(window,
                        text="Номер задания",
                        font=("Arial", 12, "bold"),
                        bg="white",
                        fg="navy")


number_label.pack(pady=4)


number_entry = tk.Entry(window,
                        font=("Arial", 12),
                        width=30)


number_entry.pack(pady=5)


result_label = tk.Label(window,
                        text="Добро пожаловать!",
                        font=("Arial", 11, "bold"),
                        bg="navy",
                        fg="white",
                        width=45,
                        pady=12)


result_label.pack(pady=15)


add_button = tk.Button(window,
                        text="Добавить задание",
                        font=("Arial", 11, "bold"),
                        bg="lightblue",
                        fg="white",
                        width=25)


add_button.pack(pady=5)


snow_button = tk.Button(window,
                        text="Показать задания",
                        font=("Arial", 11, "bold"),
                        bg="lightblue",
                        fg="white",
                        width=25)


snow_button.pack(pady=5)


done_button = tk.Button(window,
                        text="Отметить выполнение",
                        font=("Arial", 11, "bold"),
                        bg="lightblue",
                        fg="white",
                        width=25)


done_button.pack(pady=5)


count_button = tk.Button(window,
                        text="Осталось заданий",
                        font=("Arial", 11, "bold"),
                        bg="lightblue",
                        fg="white",
                        width=25)


count_button.pack(pady=5)


funkcii.connect_button(tasks, subject_entry, task_entry,
                        date_entry, number_entry, result_label,
                        add_button, snow_button, done_button,
                        count_button)


window.mainloop()

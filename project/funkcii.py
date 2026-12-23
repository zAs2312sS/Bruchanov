import tkinter as tk


completed_tasks = []



def add_task(tasks, subject, homework, date):
    new_task = subject + " - " + homework + " Срок: " + date
    tasks.append(new_task)



def show_tasks(tasks):
    text = ""
    number = 1
    if len(tasks) == 0:
        return "Пока нет заданий"
    for task in tasks:
        if number in completed_tasks:
            status = "Выполнено"
        else:
            status = "Не выполнено"
        text = text + str(number) + ". " + task + " - " + status + "\n"
        number = number + 1
    return text



def mark_done(tasks, number):
    if number.isdigit() == False:
        return "Введите номер задания"
    number = int(number)
    if number > 0 and number <= len(tasks):
        if number not in completed_tasks:
            completed_tasks.append(number)
            return "Задание выполнено!"
        return "Уже выполнено"
    return "Такого номера нет"



def count_tasks(tasks):
    count = 0
    number = 1
    for task in tasks:
        if number not in completed_tasks:
            count = count + 1
        number = number + 1
    return count



def connect_button(
    tasks,
    subject_entry,
    task_entry,
    date_entry,
    number_entry,
    result_label,
    add_button,
    show_button,
    done_button,
    count_button,
):
    def add_click():
        subject = subject_entry.get()
        homework = task_entry.get()
        date = date_entry.get()
        if subject != "" and homework != "" and date != "":
            add_task(tasks, subject, homework, date)
            result_label.config(text="Задание успешно добавлено!")
            subject_entry.delete(0, "end")
            task_entry.delete(0, "end")
            date_entry.delete(0, "end")
        else:
            result_label.config(text="Заполните все поля!")


    def show_click():
        result_label.config(text=show_tasks(tasks))


    def done_click():
        number = number_entry.get()
        result = mark_done(tasks, number)
        result_label.config(text=result)
        number_entry.delete(0, "end")


    def count_click():
        count = count_tasks(tasks)
        result_label.config(text="Осталось заданий: " + str(count))


    add_button.config(command=add_click)
    show_button.config(command=show_click)
    done_button.config(command=done_click)
    count_button.config(command=count_click)



if __name__ == "__main__":
    root = tk.Tk()
    root.title("Планировщик заданий")
    root.geometry("420x460")
    tasks_list = []


    tk.Label(root, text="Предмет:").pack(pady=(10, 0))
    subject_entry = tk.Entry(root, width=40)
    subject_entry.pack()


    tk.Label(root, text="Задание:").pack(pady=(5, 0))
    task_entry = tk.Entry(root, width=40)
    task_entry.pack()


    tk.Label(root, text="Срок:").pack(pady=(5, 0))
    date_entry = tk.Entry(root, width=40)
    date_entry.pack()


    add_button = tk.Button(root, text="Добавить задание")
    add_button.pack(pady=8)


    tk.Label(root, text="Номер выполненного задания:").pack(pady=(5, 0))
    number_entry = tk.Entry(root, width=15)
    number_entry.pack()


    done_button = tk.Button(root, text="Отметить выполненным")
    done_button.pack(pady=5)


    show_button = tk.Button(root, text="Показать все задания")
    show_button.pack(pady=5)


    count_button = tk.Button(root, text="Сколько осталось")
    count_button.pack(pady=5)


    result_label = tk.Label(root, text="", justify="left", fg="blue")
    result_label.pack(pady=10)


    connect_button(
        tasks_list,
        subject_entry,
        task_entry,
        date_entry,
        number_entry,
        result_label,
        add_button,
        show_button,
        done_button,
        count_button,
    )

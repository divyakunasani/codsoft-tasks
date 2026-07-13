import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("400x500")

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task.strip() == "":
        messagebox.showwarning("Warning", "Please enter a task.")
    else:
        tasks.append(task)
        update_list()
        task_entry.delete(0, tk.END)

def update_list():
    task_list.delete(0, tk.END)
    for task in tasks:
        task_list.insert(tk.END, task)

def delete_task():
    try:
        selected = task_list.curselection()[0]
        tasks.pop(selected)
        update_list()
    except:
        messagebox.showwarning("Warning", "Please select a task.")

def update_task():
    try:
        selected = task_list.curselection()[0]
        new_task = task_entry.get()

        if new_task.strip() == "":
            messagebox.showwarning("Warning", "Enter new task.")
        else:
            tasks[selected] = new_task
            update_list()
            task_entry.delete(0, tk.END)

    except:
        messagebox.showwarning("Warning", "Please select a task.")

# Heading
title = tk.Label(root, text="TO-DO LIST", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Entry Box
task_entry = tk.Entry(root, width=35, font=("Arial", 12))
task_entry.pack(pady=10)

# Buttons
add_btn = tk.Button(root, text="Add Task", width=15, bg="green", fg="white", command=add_task)
add_btn.pack(pady=5)

update_btn = tk.Button(root, text="Update Task", width=15, bg="blue", fg="white", command=update_task)
update_btn.pack(pady=5)

delete_btn = tk.Button(root, text="Delete Task", width=15, bg="red", fg="white", command=delete_task)
delete_btn.pack(pady=5)

# Listbox
task_list = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
task_list.pack(pady=15)

# Exit Button
exit_btn = tk.Button(root, text="Exit", width=15, bg="black", fg="white", command=root.destroy)
exit_btn.pack(pady=10)

root.mainloop()
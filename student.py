import tkinter as tk
from tkinter import messagebox

students = []

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    marks = marks_entry.get()

    if name == "" or roll == "" or marks == "":
        messagebox.showwarning("Error","Please fill all fields")
        return

    student = f"Name: {name} | Roll: {roll} | Marks: {marks}"
    students.append(student)
    listbox.insert(tk.END, student)

    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)

def delete_student():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)
    else:
        messagebox.showwarning("Error","Select student first")

window = tk.Tk()
window.title("Student Management System")
window.geometry("400x400")

title = tk.Label(window, text="Student Management System", font=("Arial",16))
title.pack(pady=10)

name_label = tk.Label(window,text="Name")
name_label.pack()
name_entry = tk.Entry(window)
name_entry.pack()

roll_label = tk.Label(window,text="Roll No")
roll_label.pack()
roll_entry = tk.Entry(window)
roll_entry.pack()

marks_label = tk.Label(window,text="Marks")
marks_label.pack()
marks_entry = tk.Entry(window)
marks_entry.pack()

add_button = tk.Button(window,text="Add Student",command=add_student)
add_button.pack(pady=5)

delete_button = tk.Button(window,text="Delete Student",command=delete_student)
delete_button.pack(pady=5)

listbox = tk.Listbox(window,width=50)
listbox.pack(pady=10)

window.mainloop()
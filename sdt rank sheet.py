import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# CSV File setup
filename = "student_report.csv"
fields = ['Roll No', 'Name', 'Total', 'Average', 'Grade', 'Status']

if not os.path.exists(filename):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fields)

# Grade Calculation
def calculate_grade(avg):
    if avg >= 90:
        return "A+", "Pass"
    elif avg >= 80:
        return "A", "Pass"
    elif avg >= 70:
        return "B", "Pass"
    elif avg >= 60:
        return "C", "Pass"
    elif avg >= 50:
        return "D", "Pass"
    else:
        return "F", "Fail"

# Function to Add Student
def add_student():
    roll = roll_entry.get()
    name = name_entry.get()
    try:
        eng = int(eng_entry.get())
        math = int(math_entry.get())
        sci = int(sci_entry.get())
        soc = int(soc_entry.get())
        comp = int(comp_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numeric marks only!")
        return

    total = eng + math + sci + soc + comp
    avg = total / 5
    grade, status = calculate_grade(avg)

    # Add to table
    tree.insert("", "end", values=(roll, name, total, f"{avg:.2f}", grade, status))

    # Write to CSV
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, total, f"{avg:.2f}", grade, status])

    messagebox.showinfo("Success", f"Record saved for {name}!")
    clear_fields()

# Clear input fields
def clear_fields():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    eng_entry.delete(0, tk.END)
    math_entry.delete(0, tk.END)
    sci_entry.delete(0, tk.END)
    soc_entry.delete(0, tk.END)
    comp_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Student Report Card Generator")
root.geometry("850x600")
root.config(bg="#f0f4f7")

title_label = tk.Label(root, text="🎓 Student Report Card Generator", font=("Arial", 20, "bold"), bg="#1e3d59", fg="white", pady=10)
title_label.pack(fill="x")

frame = tk.Frame(root, bg="#f0f4f7", padx=20, pady=10)
frame.pack(pady=10)

# Input Labels and Entries
tk.Label(frame, text="Roll No:", font=("Arial", 12), bg="#f0f4f7").grid(row=0, column=0, padx=10, pady=5)
roll_entry = tk.Entry(frame, width=15)
roll_entry.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Name:", font=("Arial", 12), bg="#f0f4f7").grid(row=0, column=2, padx=10, pady=5)
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=3, pady=5)

# Subject Marks
tk.Label(frame, text="English:", font=("Arial", 12), bg="#f0f4f7").grid(row=1, column=0, padx=10, pady=5)
eng_entry = tk.Entry(frame, width=10)
eng_entry.grid(row=1, column=1)

tk.Label(frame, text="Maths:", font=("Arial", 12), bg="#f0f4f7").grid(row=1, column=2, padx=10, pady=5)
math_entry = tk.Entry(frame, width=10)
math_entry.grid(row=1, column=3)

tk.Label(frame, text="Science:", font=("Arial", 12), bg="#f0f4f7").grid(row=2, column=0, padx=10, pady=5)
sci_entry = tk.Entry(frame, width=10)
sci_entry.grid(row=2, column=1)

tk.Label(frame, text="Social:", font=("Arial", 12), bg="#f0f4f7").grid(row=2, column=2, padx=10, pady=5)
soc_entry = tk.Entry(frame, width=10)
soc_entry.grid(row=2, column=3)

tk.Label(frame, text="Computer:", font=("Arial", 12), bg="#f0f4f7").grid(row=3, column=0, padx=10, pady=5)
comp_entry = tk.Entry(frame, width=10)
comp_entry.grid(row=3, column=1)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f4f7")
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Student", font=("Arial", 12, "bold"), bg="#007bff", fg="white", width=15, command=add_student)
add_btn.grid(row=0, column=0, padx=20)

clear_btn = tk.Button(btn_frame, text="Clear Fields", font=("Arial", 12, "bold"), bg="#6c757d", fg="white", width=15, command=clear_fields)
clear_btn.grid(row=0, column=1, padx=20)

# Treeview Table
tree_frame = tk.Frame(root)
tree_frame.pack(pady=10)

columns = ("Roll No", "Name", "Total", "Average", "Grade", "Status")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120, anchor="center")

tree.pack(fill="both", expand=True)

# Run App
root.mainloop()

import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Προσοχή", "Παρακαλώ γράψε μια εργασία!")

def delete_task():
    try:
        selected_task_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_task_index)
    except IndexError:
        messagebox.showwarning("Προσοχή", "Επίλεξε μια εργασία για διαγραφή!")

def clear_all_tasks():
    task_listbox.delete(0, tk.END)

# Βασικό παράθυρο
root = tk.Tk()
root.title("To-Do List App")
root.geometry("350x450")
root.configure(bg="#f4f4f4")

# Τίτλος
title_label = tk.Label(root, text="Οι Εργασίες Μου", font=("Arial", 18, "bold"), bg="#f4f4f4", pady=10)
title_label.pack()

# Πεδίο εισαγωγής νέας εργασίας
task_entry = tk.Entry(root, font=("Arial", 14), width=24)
task_entry.pack(pady=10)

# Κουμπί Προσθήκης
add_button = tk.Button(root, text="Προσθήκη Εργασίας", bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), command=add_task)
add_button.pack(pady=5)

# Λίστα εργασιών
frame = tk.Frame(root)
frame.pack(pady=10)

task_listbox = tk.Listbox(frame, width=30, height=10, font=("Arial", 12), selectbackground="#a6a6a6")
task_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

# Μπάρα κύλισης για τη λίστα
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
task_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=task_listbox.yview)

# Κουμπί Διαγραφής
delete_button = tk.Button(root, text="Διαγραφή Επιλεγμένης", bg="#f44336", fg="white", font=("Arial", 12, "bold"), command=delete_task)
delete_button.pack(pady=5)

# Κουμπί Καθαρισμού
clear_button = tk.Button(root, text="Καθαρισμός Όλων", bg="#aa00ff", fg="white", font=("Arial", 12, "bold"), command=clear_all_tasks)
clear_button.pack(pady=5)

root.mainloop()
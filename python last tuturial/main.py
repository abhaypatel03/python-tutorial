import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Abhay Text Editor 😆")
root.geometry("600x400")
root.config(bg="pink")

# Text Area
text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
)
text.pack(expand=True, fill=tk.BOTH)

# Functions
def new_file():
    text.delete(1.0, tk.END)

def open_file():
    text.delete(1.0, tk.END)
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        text.delete(1.0, tk.END)
        with open(file_path, "r") as file:
            text.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))
    messagebox.showinfo("Success", "File saved successfully!")     

def exit_app():
    root.destroy()

# Menu
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)
menu.add_cascade(label="Edit", menu=file_menu)
menu.add_cascade(label="Help", menu=file_menu)
menu.add_cascade(label="View", menu=file_menu)
menu.add_cascade(label="Tools", menu=file_menu)
menu.add_cascade(label="Window", menu=file_menu)        



file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()   
file_menu.add_command(label="Exit", command=exit_app)

root.mainloop()
import tkinter as tk
from tkinter import filedialog, messagebox
root = tk.Tk()
root.geometry("400x300")
root.config(bg="pink")
root.title("ABHAY TEXT EDITOR 😆")
text=tk.Text(
    root,
    wrap=tk.WORD,
    font=("Arial", 20),
    bg="yellow"
)
text.pack(expand=True, fill=tk.BOTH)

def new_file():
    text.delete(1.0, tk.END)

def opne_file():
    text.delete(1.0, tk.END)
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    messagebox.showinfo("Success", "File opened successfully!")
    if file_path:
        with open(file_path, "r") as file:
            text.insert(tk.END, file.read())
        messagebox.showinfo("Success", "File opened successfully!")

def save_file():
      file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
      if file_path:
        with open(file_path,"w")as file:
            file.write(text.get(1.0,tk.END))
        messagebox.showinfo("Success", "File saved successfully!")
def exit_app():
    root.destroy()
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=opne_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)
root.mainloop()
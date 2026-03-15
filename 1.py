import tkinter as tk
from tkinter import filedialog
root =tk.Tk()
root.title("ABHAY TEXT EDITOR")
root.geometry("300x300")
root.configure(bg="lightblue")

text=tk.Text(
    root,
    wrap=tk.WORD,
    font=("Times New Roman", 12)
    )
# text.pack(fill=tk.BOTH, expand=True)
def new_file(): 
    text.delete(1.0, tk.END)


def open_file():
    
    text.delete(1.0, tk.END)
    
    file_path = filedialog.askopenfilename(
    filetypes = [('Text Files', '*.txt'),('All Files', '*.*')]
    )
    if file_path:
        text.delete(1.0, tk.END)
        with open(file_path, 'r') as file:
            text.insert(tk.END, file.read())


def save_file():
     file_path = filedialog.asksaveasfilename(
         defaultextension=".txt",
         filetypes = [('Text Files', '*.txt'),('All Files', '*.*')]
         )
     if file_path:
         with open(file_path, 'w') as file:
             file.write(text.get(1.0, tk.END))


def exit_app():
    root.destroy()


menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Exit", command=exit_app)




root.mainloop()
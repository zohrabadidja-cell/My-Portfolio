import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import csv

# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("File Manager")
root.geometry("800x600")

# منطقة النص
text_area = tk.Text(root, wrap='word')
text_area.pack(expand=True, fill='both')

# --- الوظائف ---

def new_file():
    text_area.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("CSV Files", "*.csv")])
    if file_path:
        text_area.delete(1.0, tk.END)
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            text_area.insert(tk.END, content)

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", 
                                             filetypes=[("Text Files", "*.txt"), ("CSV Files", "*.csv")])
    if file_path:
        with open(file_path, 'w', encoding='utf-8') as file:
            content = text_area.get(1.0, tk.END)
            file.write(content)
        messagebox.showinfo("Save", "File saved successfully!")

def find_text():
    word = simpledialog.askstring("Find", "Enter word to search:")
    text_area.tag_remove('found', '1.0', tk.END)
    if word:
        idx = '1.0'
        while True:
            idx = text_area.search(word, idx, nocase=1, stopindex=tk.END)
            if not idx:
                break
            lastidx = f"{idx}+{len(word)}c"
            text_area.tag_add('found', idx, lastidx)
            idx = lastidx
        text_area.tag_config('found', background='yellow')

# --- القائمة ---
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Find", command=find_text)

menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)

# تشغيل البرنامج
root.mainloop()



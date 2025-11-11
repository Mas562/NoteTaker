import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import os

NOTES_FILE = "notes.txt"

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def save_note():
    content = text_input.get("1.0", tk.END).strip()
    if not content:
        messagebox.showwarning("Внимание", "Заметка пустая!")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}]\n{content}\n\n")

    text_input.delete("1.0", tk.END)
    refresh_notes_display()

def clear_all():
    if messagebox.askyesno("Подтверждение", "Удалить все заметки? Это действие нельзя отменить!"):
        if os.path.exists(NOTES_FILE):
            os.remove(NOTES_FILE)
        refresh_notes_display()

def refresh_notes_display():
    notes = load_notes()
    notes_display.config(state=tk.NORMAL)
    notes_display.delete("1.0", tk.END)
    notes_display.insert("1.0", notes if notes else "Заметок пока нет.")
    notes_display.config(state=tk.DISABLED)

# Основное окно
root = tk.Tk()
root.title("📝 Note Taker — Мини-менеджер заметок")
root.geometry("600x500")
root.resizable(True, True)

# Верхняя панель — ввод
input_frame = ttk.Frame(root, padding="10")
input_frame.pack(fill=tk.X)

ttk.Label(input_frame, text="Новая заметка:").pack(anchor=tk.W)
text_input = tk.Text(input_frame, height=5, wrap=tk.WORD)
text_input.pack(fill=tk.X, pady=(5, 10))

button_frame = ttk.Frame(input_frame)
button_frame.pack(fill=tk.X)
ttk.Button(button_frame, text="💾 Сохранить", command=save_note).pack(side=tk.LEFT)
ttk.Button(button_frame, text="🗑️ Очистить всё", command=clear_all).pack(side=tk.RIGHT)

# Нижняя панель — просмотр
ttk.Label(root, text="Ваши заметки:").pack(anchor=tk.W, padx=10)
notes_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED)
notes_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Инициализация
refresh_notes_display()

root.mainloop()
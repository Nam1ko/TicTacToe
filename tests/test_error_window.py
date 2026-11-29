import tkinter as tk
from tkinter import messagebox

def test_error_window():
    root = tk.Tk()
    root.withdraw()

    messagebox.showerror(
        "Ошибка",
        "Произошла ошибка:\nТест",
        parent=root
    )

    root.destroy()

if __name__ == "__main__":
    test_error_window()
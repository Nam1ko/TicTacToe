import tkinter as tk
from tkinter import messagebox

from presentation.main_window import MainWindow

def main():
    root = tk.Tk()

    try:
        MainWindow(root)
        root.mainloop()

    except Exception as error:
        messagebox.showerror(
            "Ошибка приложения",
            f"Произошла ошибка:\n{error}",
            parent=root
        )

    finally:
        try:
            root.destroy()
        except tk.TclError:
            pass

if __name__ == "__main__":
    main()
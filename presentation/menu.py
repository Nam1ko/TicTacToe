import tkinter as tk

class Menu:
    def __init__(self, root, main_window):
        self.root = root
        self.main_window = main_window

        self.frame = tk.Frame(root)

        self.title_label = tk.Label(
            self.frame,
            text="Крестики-Нолики",
            font=("Calibri", 24, "bold")
        )
        self.title_label.pack(pady=40)

        self.play_button = tk.Button(
            self.frame,
            text="Играть",
            font=("Calibri", 18),
            width=15,
            command=self.main_window.start_game
        )
        self.play_button.pack(pady=15)

        self.exit_button = tk.Button(
            self.frame,
            text="Выход",
            font=("Calibri", 18),
            width=15,
            command=self.root.destroy
        )
        self.exit_button.pack(pady=15)

    def show(self):
        self.frame.pack(expand=True, fill="both")

    def hide(self):
        self.frame.pack_forget()
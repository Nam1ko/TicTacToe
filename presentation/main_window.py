import tkinter as tk
from tkinter import messagebox

from application.game_service import GameService
from presentation.menu import Menu

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.game_service = GameService()
        self.winning_line = None
        self.game_menu_added = False

        self.root.title("Крестики-нолики")
        self.root.geometry("300x360")
        self.root.minsize(260, 320)
        self.root.resizable(True, True)

        self.menu_bar = tk.Menu(self.root)

        self.game_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.game_menu.add_command(
            label="Начать сначала",
            command=self.start_game
        )
        self.game_menu.add_command(
            label="Вернуться в меню",
            command=self.return_to_menu
        )

        self.settings_menu = tk.Menu(self.menu_bar, tearoff=0)

        self.window_size = tk.StringVar(value="300x360")

        self.settings_menu.add_radiobutton(
            label="300 × 360",
            variable=self.window_size,
            value="300x360",
            command=lambda: self.change_window_size("300x360")
        )

        self.settings_menu.add_radiobutton(
            label="600 × 600",
            variable=self.window_size,
            value="600x600",
            command=lambda: self.change_window_size("600x600")
        )

        self.settings_menu.add_radiobutton(
            label="800 × 700",
            variable=self.window_size,
            value="800x700",
            command=lambda: self.change_window_size("800x700")
        )

        self.settings_menu.add_radiobutton(
            label="1024 × 768",
            variable=self.window_size,
            value="1024x768",
            command=lambda: self.change_window_size("1024x768")
        )

        self.menu_bar.add_cascade(
            label="Настройки",
            menu=self.settings_menu
        )

        self.root.config(menu=self.menu_bar)

        self.menu = Menu(self.root, self)

        self.game_frame = tk.Frame(self.root)

        self.game_frame.columnconfigure(0, weight=1)
        self.game_frame.rowconfigure(0, weight=0)
        self.game_frame.rowconfigure(1, weight=1)
        self.game_frame.rowconfigure(2, weight=0)

        self.status_label = tk.Label(
            self.game_frame,
            text="Ход: X",
            font=("Calibri", 18)
        )
        self.status_label.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=5
        )

        self.board_frame = tk.Frame(self.game_frame)
        self.board_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        self.board_frame.grid_propagate(False)

        self.buttons = []

        for position in range(9):
            button = tk.Button(
                self.board_frame,
                text="",
                font=("Calibri", 24),
                fg="black",
                disabledforeground="black",
                command=lambda p=position: self.handle_move(p)
            )

            button.grid(
                row=position // 3,
                column=position % 3,
                sticky="nsew",
                padx=2,
                pady=2
            )

            self.buttons.append(button)

        for index in range(3):
            self.board_frame.rowconfigure(
                index,
                weight=1,
                uniform="cells"
            )

            self.board_frame.columnconfigure(
                index,
                weight=1,
                uniform="cells"
            )

        self.buttons_frame = tk.Frame(self.game_frame)
        self.buttons_frame.grid(
            row=2,
            column=0,
            pady=5
        )

        self.restart_button = tk.Button(
            self.buttons_frame,
            text="Играть снова",
            font=("Calibri", 11),
            command=self.restart_game
        )
        self.restart_button.pack(side="left", padx=3)

        self.menu_button = tk.Button(
            self.buttons_frame,
            text="В меню",
            font=("Calibri", 11),
            command=self.return_to_menu
        )
        self.menu_button.pack(side="left", padx=3)

        self.buttons_frame.grid_remove()

        self.menu.show()

    def change_window_size(self, size):
        self.window_size.set(size)
        self.root.geometry(size)

    def start_game(self):
        self.menu.hide()

        if not self.game_menu_added:
            self.menu_bar.insert_cascade(
                0,
                label="Игра",
                menu=self.game_menu
            )
            self.game_menu_added = True

        self.restart_game()
        self.game_frame.pack(expand=True, fill="both")

    def handle_move(self, position):
        try:
            if not self.game_service.make_move(position):
                return

            self.update_board()

            winner = self.game_service.get_winner()

            if winner:
                self.winning_line = self.game_service.get_winning_line()

                self.status_label.config(
                    text=f"Победили: {winner}!"
                )

                self.finish_game()

            elif self.game_service.is_draw():
                self.status_label.config(text="Ничья!")
                self.finish_game()

            else:
                current_player = self.game_service.get_current_player()

                self.status_label.config(
                    text=f"Ход: {current_player}"
                )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось выполнить ход:\n{error}",
                parent=self.root
            )

    def update_board(self):
        board = self.game_service.get_board()

        for position, symbol in enumerate(board):
            self.buttons[position].config(text=symbol)

    def finish_game(self):
        for position, button in enumerate(self.buttons):
            if self.winning_line and position in self.winning_line:
                button.config(
                    state="disabled",
                    fg="black",
                    disabledforeground="black"
                )
            else:
                button.config(
                    state="disabled",
                    fg="gray",
                    disabledforeground="gray"
                )

        self.buttons_frame.grid()

    def restart_game(self):
        try:
            self.game_service.restart()
            self.winning_line = None

            for button in self.buttons:
                button.config(
                    text="",
                    state="normal",
                    fg="black",
                    disabledforeground="black"
                )

            self.status_label.config(text="Ход: X")
            self.buttons_frame.grid_remove()

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось начать новую игру:\n{error}",
                parent=self.root
            )

    def return_to_menu(self):
        self.game_frame.pack_forget()
        self.restart_game()

        if self.game_menu_added:
            self.menu_bar.delete("Игра")
            self.game_menu_added = False

        self.menu.show()
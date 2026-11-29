class TicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.winner = None
        self.is_draw = False

    def make_move(self, position):
        if self.winner or self.is_draw:
            return False

        if position < 0 or position >= 9:
            return False

        if self.board[position] != "":
            return False

        self.board[position] = self.current_player

        if self.check_winner():
            self.winner = self.current_player
        elif "" not in self.board:
            self.is_draw = True
        else:
            self.current_player = "O" if self.current_player == "X" else "X"

        return True

    def get_winning_line(self):
        combinations = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in combinations:
            if (
                self.board[a] != ""
                and self.board[a] == self.board[b]
                and self.board[b] == self.board[c]
            ):
                return a, b, c

        return None

    def check_winner(self):
        return self.get_winning_line() is not None
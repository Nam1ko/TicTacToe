from domain.game import TicTacToe

class GameService:
    def __init__(self):
        self.game = TicTacToe()

    def make_move(self, position):
        return self.game.make_move(position)

    def get_board(self):
        return self.game.board

    def get_current_player(self):
        return self.game.current_player

    def get_winner(self):
        return self.game.winner

    def is_draw(self):
        return self.game.is_draw

    def is_finished(self):
        return self.game.winner is not None or self.game.is_draw

    def restart(self):
        self.game.reset()

    def get_winning_line(self):
        return self.game.get_winning_line()
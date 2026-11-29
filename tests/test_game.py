import unittest

from domain.game import TicTacToe

class TestTicTacToe(unittest.TestCase):
    def setUp(self):
        self.game = TicTacToe()

    def test_initial_state(self):
        self.assertEqual(self.game.board, [""] * 9)
        self.assertEqual(self.game.current_player, "X")
        self.assertIsNone(self.game.winner)
        self.assertFalse(self.game.is_draw)

    def test_make_move(self):
        result = self.game.make_move(0)

        self.assertTrue(result)
        self.assertEqual(self.game.board[0], "X")
        self.assertEqual(self.game.current_player, "O")

    def test_players_alternate(self):
        self.game.make_move(0)
        self.game.make_move(1)

        self.assertEqual(self.game.board[0], "X")
        self.assertEqual(self.game.board[1], "O")
        self.assertEqual(self.game.current_player, "X")

    def test_cannot_use_occupied_cell(self):
        self.game.make_move(0)
        result = self.game.make_move(0)

        self.assertFalse(result)
        self.assertEqual(self.game.current_player, "O")

    def test_cannot_make_move_outside_board(self):
        self.assertFalse(self.game.make_move(-1))
        self.assertFalse(self.game.make_move(9))

        self.assertEqual(self.game.board, [""] * 9)

    def test_horizontal_win(self):
        for position in [0, 3, 1, 4, 2]:
            self.game.make_move(position)

        self.assertEqual(self.game.winner, "X")
        self.assertEqual(self.game.get_winning_line(), (0, 1, 2))

    def test_vertical_win(self):
        for position in [0, 1, 3, 2, 6]:
            self.game.make_move(position)

        self.assertEqual(self.game.winner, "X")
        self.assertEqual(self.game.get_winning_line(), (0, 3, 6))

    def test_diagonal_win(self):
        for position in [0, 1, 4, 2, 8]:
            self.game.make_move(position)

        self.assertEqual(self.game.winner, "X")
        self.assertEqual(self.game.get_winning_line(), (0, 4, 8))

    def test_other_diagonal_win(self):
        for position in [2, 0, 4, 1, 6]:
            self.game.make_move(position)

        self.assertEqual(self.game.winner, "X")
        self.assertEqual(self.game.get_winning_line(), (2, 4, 6))

    def test_draw(self):
        moves = [0, 1, 2, 4, 3, 5, 7, 6, 8]

        for position in moves:
            self.game.make_move(position)

        self.assertTrue(self.game.is_draw)
        self.assertIsNone(self.game.winner)

    def test_cannot_make_move_after_win(self):
        for position in [0, 3, 1, 4, 2]:
            self.game.make_move(position)

        result = self.game.make_move(5)

        self.assertFalse(result)
        self.assertEqual(self.game.board[5], "")

    def test_cannot_make_move_after_draw(self):
        moves = [0, 1, 2, 4, 3, 5, 7, 6, 8]

        for position in moves:
            self.game.make_move(position)

        self.assertFalse(self.game.make_move(0))

if __name__ == "__main__":
    unittest.main()
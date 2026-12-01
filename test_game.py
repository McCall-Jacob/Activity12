import unittest
from game import Game
from player import Player
from board import Board

class TestGame(unittest.TestCase):
    # def __init__(self):
    #     super().__init__()

    def test_call_all(self):
        self.test_only_two_players_per_game()
        self.test_check_valid_player_mark()
        self.test_update_player_win_loss_tie_data()
        self.test_check_for_valid_winner()

    def test_only_two_players_per_game(self):
        b = Board()
        p1 = Player('X')
        p2 = Player('O')
        players = []
        players.append(p1)
        players.append(p2)
        gm = Game(b, players)

        self.assertIsInstance(players[0], Player)
        self.assertIsInstance(players[1], Player)
    
        self.assertTrue(gm.two_players(players))
    
    def test_check_valid_player(self):
        b = Board()
        p1 = Player('X')
        
        #assuming that select_cell returns coordinates + player mark?
        marked_cell = p1.select_cell(0,0)
        b.set_cell_value(marked_cell, 0, 0)
        self.assertEqual(b.get_cell_value(0,0), 'X')

    def test_update_player_win_loss_tie_data(self):
        bd = Board()
        p1 = Player('X')
        gm = Game(bd, p1)
        self.assertTrue(gm.update_player_data(bd, p1))

    def test_check_for_valid_winner(self):
        bd = Board()
        p1 = Player('X')
        gm = Game(bd, p1)
        bd.set_cell_value(0,0,'X')
        bd.set_cell_value(0,1,'X')
        bd.set_cell_value(0,2,'X')
        self.assertTrue(gm.valid_win(bd, p1))

if __name__ == "__main__":
    unittest.main()

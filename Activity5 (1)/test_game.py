import unittest
from game import Game
from player import Player
from board import Board

class TestGame(unittest.TestCase):
    # def __init__(self):
    #     super().__init__()

    def test_call_all(self):
        self.test_only_two_players_per_game()
        self.test_check_valid_player()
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
        x, y, mark = p1.select_cell(0,0)
        b.set_cell_value(x, y, mark)
        self.assertEqual(b.get_cell_value(0,0), 'X')

    def test_update_player_win_loss_tie_data(self):
        bd = Board()
        p1 = Player('X')
        p2 = Player('O')
        gm = Game(bd, p1)
        old_win = p1.win
        bd.set_cell_value(0,0,'X')
        bd.set_cell_value(0,1,'X')
        bd.set_cell_value(0,2,'X')
        self.assertTrue(gm.update_player_data(bd, p1, p2))
        self.assertGreater(p1.win, old_win)

    def test_check_for_valid_winner(self):
        bd = Board()
        p1 = Player('X')
        gm = Game(bd, p1)
        bd.set_cell_value(0,0,'X')
        bd.set_cell_value(0,1,'X')
        bd.set_cell_value(0,2,'X')
        self.assertTrue(gm.valid_win(bd, p1))

    #New Requirements
    # add extra to check if mark is alredy taken
    def test_cell_already_marked(self):
        bd = Board()
        p1 = Player('X')
        gm = Game(bd, p1)

        #Other player marks 0,0 cell
        bd.set_cell_value(0,0,'O')
        #p1 tries marking 0,0 cell
        x, y, mark = p1.select_cell(0,0)
        self.assertFalse(bd.set_cell_value(x, y, mark))

if __name__ == "__main__":
    unittest.main()

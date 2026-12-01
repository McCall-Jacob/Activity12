import player, unittest

class TestPlayer(unittest.TestCase):
    # def __init__(self):
    #     super().__init__()

    def test_call_all(self):
        self.test_select_cell()

    def test_select_cell(self):
        p1 = player.Player('X')
        x, y, mark = p1.select_cell(0,0)
        self.assertGreater(x, 2)
        self.assertGreater(y, 2)
        self.assertLess(x, 0)
        self.assertLess(y, 0)
        self.assertEqual(mark, 'X')


    # def valid_player_mark_cell_test(self):
    #     # ? b = board.Board()
    #     p1 = player.Player('X')
    #     p1.select_cell(0,0)
    #     self.assertEqual
        
if __name__ == "__main__":
    unittest.main()


    
import player, unittest

class TestPlayer(unittest.TestCase):
    # def __init__(self):
    #     super().__init__()

    def test_call_all(self):
        self.test_select_cell()

    def test_select_cell(self):
        p1 = player.Player('X')
        x, y, mark = p1.select_cell(0,0)
        self.assertLess(x, 2)
        self.assertLess(y, 2)
        self.assertGreater(x, -1)
        self.assertGreater(y, -1)
        self.assertEqual(mark, 'X')

        #New Requirements
        # we can add out of bounds test

        
if __name__ == "__main__":
    unittest.main()


    
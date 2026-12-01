import unittest
from board import Board

class TestBoard(unittest.TestCase):
    def test_call_all(self):
        self.test_set_up_board()
        self.test_reset_board_test()
        self.test_set_square_value()
        self.test_get_square_value()

    def test_set_up_board(self):
        bd =  Board()
        self.assertIsNone(bd)

    def test_reset_board(self):
        bd = Board()
        self.assertTrue(bd.reset())

    def test_set_square_value(self):
        bd = Board()
        self.assertTrue(bd.set_cell_value(0,0, 'x'))
        self.assertFalse(bd.set_cell_value(0,0, 'x'))
        self.assertFalse(bd.set_cell_value(-1,0, 'x'))
        self.assertFalse(bd.set_cell_value(0,3, 'x'))

    def test_get_square_value(self):
        bd = Board()
        bd.set_cell_value(1,1,'X')
        square_value = bd.get_cell_value(1, 1)
        self.assertEqual(square_value, 'X')
        self.assertFalse(square_value, 'O')
        self.assertFalse(square_value, '[]')

if __name__ == "__main__":
    unittest.main()
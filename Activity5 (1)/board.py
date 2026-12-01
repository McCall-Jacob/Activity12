class Board:
    def __init__(self):
        self.grid = [['[]', '[]', '[]'], ['[]', '[]', '[]'], ['[]', '[]', '[]']] 

    def set_cell_value(self, x, y, mark):
        if x > -1 and x < 3 and y > -1 and y < 3:
            self.grid[x][y] = mark
            return True
        return False

    def get_cell_value(self, x, y):

        return self.grid[x][y]

    def reset(self):
        self.grid = [['[]', '[]', '[]'], ['[]', '[]', '[]'], ['[]', '[]', '[]']] 

        return True

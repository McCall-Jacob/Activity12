class Player:
    def __init__(self, mark, name="Tod"):
        self.mark = mark 

    def select_cell(self, x, y):
        return 0, 0, self.mark


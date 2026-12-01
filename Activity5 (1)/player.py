class Player:
    def __init__(self, mark, name="Tod"):
        self.mark = mark 
        self.win = 0
        self.loss = 0
        self.tie = 0

        # need player stats

    def select_cell(self, x, y):
        if(0 <= x and x < 3 and 0 <= y and y < 3):
            return x, y, self.mark 

        return -1, -1, '[]'

from board import Board
from player import Player

class Game:
    def __init__(self, b, players):
        self.board = b
        self.players = players

    # def mark_board(self, board, player):
    #     pass
    
    def valid_win(self, bd: Board , pl: Player):

        pl_m = pl.mark
        #Horizontal wins
        if (bd.get_cell_value(0, 0) == pl_m) and bd.get_cell_value(0, 1) == pl_m and (bd.get_cell_value(0, 2) == pl_m):
           return True
        if (bd.get_cell_value(1, 0) == pl_m) and bd.get_cell_value(1, 1) == pl_m and (bd.get_cell_value(1, 2) == pl_m):
           return True
        if (bd.get_cell_value(2, 0) == pl_m) and bd.get_cell_value(2, 1) == pl_m and (bd.get_cell_value(2, 2) == pl_m):
           return True
        #Vertical wins
        if (bd.get_cell_value(0, 0) == pl_m) and bd.get_cell_value(1, 0) == pl_m and (bd.get_cell_value(2, 0) == pl_m):
           return True
        if (bd.get_cell_value(0, 1) == pl_m) and bd.get_cell_value(1, 1) == pl_m and (bd.get_cell_value(2, 1) == pl_m):
           return True
        if (bd.get_cell_value(0, 2) == pl_m) and bd.get_cell_value(1, 2) == pl_m and (bd.get_cell_value(2, 2) == pl_m):
           return True
        #Diagonal wins
        if (bd.get_cell_value(0, 0) == pl_m) and bd.get_cell_value(1, 1) == pl_m and (bd.get_cell_value(2, 2) == pl_m):
           return True
        if (bd.get_cell_value(0, 2) == pl_m) and bd.get_cell_value(1, 1) == pl_m and (bd.get_cell_value(2, 0) == pl_m):
           return True

        return False

    # [00][01][02]
    # [10][11][12]
    # [20][21][22]

    def update_player_data(self, bd: Board, pl: Player, p2:Player):
        ply1_win = self.valid_win(bd, pl)
        ply2_win = self.valid_win(bd, p2)

        if ply1_win:
            pl.win += 1
            p2.loss += 1
            bd.reset()
            return True
        if ply2_win:
           p2.win += 1
           pl.loss += 1
           bd.reset()
           return True

        tally = 0
        for cell in bd.grid:
           if cell == '[]':
              tally += 1
        if tally == 0:
           pl.tie += 1
           p2.tie += 1
        bd.reset()
        
        return True


    def two_players(self, player):
        l = len(player)
        if l != 2 :
            return False
        return True
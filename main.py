import test_game, test_player, test_board

def main():
    gm = test_game.GameTest()
    gm.call_all_tests()
    bd = test_board.BoardTest()
    bd.call_all_tests()
    p1 = test_player.PLayerTest()
    p1.call_all_tests()

if __name__ == "__main__":
    main()
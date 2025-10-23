import random
from utils.deck import create_deck,shuffle
from game_logic.game import init_game,play_round
if __name__ == '__main__':
    shuffle(create_deck())
    a = init_game()
    b = a['player_1']['hand']
    while b:

        play_round(a['player_1'], a['player_2'])
    if len(a['player_1']['won_pile']) > len(a['player_2']['won_pile']):
        print('Player 1 wins! GAME OVER' )
    else:
        print('Player 2 wins! GAME OVER')


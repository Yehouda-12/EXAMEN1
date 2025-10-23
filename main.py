import random
from utils.deck import create_deck,shuffle
from game_logic.game import init_game,play_round
if __name__ == '__main__':
    shuffle(create_deck())
    a = init_game()
    b = a['player_1']['hand']
    while b:

        play_round(a['player_1'], a['player_2'])


from utils.deck import create_deck, shuffle ,compare_cards


def create_player(name="AI")->dict:
    player_dict = {}
    hand = []
    won_pile = []

    player_dict["name"] = name
    player_dict["hand"] = hand
    player_dict["won_pile"] = won_pile
    return player_dict


def init_game()->dict:
    game_dict = {}

    player_1 = create_player()
    player_2 = create_player('Yehouda')

    new_deck = shuffle(create_deck())

    player_1['hand'] = new_deck[0:26]
    player_2['hand'] = new_deck[26:]

    game_dict['new_deck'] = new_deck
    game_dict["player_1"] = player_1
    game_dict["player_2"] = player_2

    return game_dict

def play_round(p1:dict,p2:dict):
    top_card_p1 = p1['hand'][0]
    top_card_p2 = p2['hand'][0]
    del p1['hand'][0]
    del p2['hand'][0]

    compare = compare_cards(top_card_p1,top_card_p2)
    if compare == 'p1':
        p1['won_pile'].append(top_card_p1)
        p1['won_pile'].append(top_card_p2)
        print('Player 1 TAKE!')


    elif compare == 'p2':
        p2['won_pile'].append(top_card_p1)
        p2['won_pile'].append(top_card_p2)
        print('Player 2 TAKE!')





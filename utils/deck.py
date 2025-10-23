import random
def create_card(rank:str,suite:str) -> dict  :
    cards = {}
    value_dict = {'A':14,
                  'K':13,
                  'Q':12,
                  'J':11,
                  '10':10,
                  '9':9,
                  '8':8,
                  '7':7,
                  '6':6,
                  '5':5,
                  '4':4,
                  '3':3,
                  '2':2,
                  '1':1,}
    cards['rank'] = rank
    cards['suite'] = suite
    cards['value'] = value_dict[rank]
    return cards



def compare_cards(p1_card:dict, p2_card:dict) -> str :

    if p1_card['value'] == p2_card['value']:
        return 'WAR'

    elif p1_card['rank'] > p2_card['rank']:
        return 'p1'

    elif p1_card['rank'] < p2_card['rank']:
        return 'p2'


def create_deck() -> list[dict] :
    cards_value = ['A', 'K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2']
    cards_deck = []
    for i in cards_value:
        cards_deck.append(create_card(i,"H"))
    for i in cards_value:
        cards_deck.append(create_card(i,"D"))
    for i in cards_value:
        cards_deck.append(create_card(i,"C"))
    for i in cards_value:
        cards_deck.append(create_card(i,"S"))

    return cards_deck


def shuffle(deck:list[dict]) -> list[dict]:
    for i in range(1000):
        index1 = random.randint(0, len(deck) - 1)
        index2 = random.randint(0, len(deck) - 1)
        if index1 != index2 :
            deck[index1], deck[index2] = deck[index2], deck[index1]
        else:
            continue

    return deck


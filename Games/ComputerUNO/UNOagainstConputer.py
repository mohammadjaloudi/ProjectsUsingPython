from random import shuffle, choice
from time import sleep

def initialize_deck():
    """
    Initializes the UNO deck with cards.
    Each color (Red, Green, Blue, Yellow) has numbers 0-9, Skip, Reverse, and +2 cards.
    The deck also includes Wild Cards (WC) and +4 cards.
    """
    colors = ["R", "G", "B", "Y"]
    cards = []
    
    for c in colors:
        for num in range(10):
            cards.append(f"{num}{c}")
        cards.append(f"S{c}")  # Skip card
        cards.append(f"R{c}")  # Reverse card
        cards.append(f"+2{c}")  # Draw Two card
    
    cards.extend(["+4"] * 4)  # Wild Draw Four cards
    cards.extend(["WC"] * 4)  # Wild Cards
    shuffle(cards)
    return cards

def deal_cards(cards, n=2, cards_per_player=10):
    """
    Deals a set number of cards to each player.
    Args:
    - cards: The shuffled deck of cards.
    - n: Number of players.
    - cards_per_player: Number of cards per player.
    
    Returns:
    - A list of player decks.
    """
    decks = [[] for _ in range(n)]
    
    for i in range(n):
        for _ in range(cards_per_player):
            card = choice(cards)
            cards.remove(card)
            decks[i].append(card)
    
    return decks

def start_game(cards):
    """
    Starts the game by selecting a valid non-special card.
    The first card cannot be a Wild, +4, Skip, or Reverse card.
    """
    card = choice(cards)
    while card[0] in ["W", "+", "S", "R"]:
        card = choice(cards)
    cards.remove(card)
    return [card]

def choose_color():
    """
    Prompts the player to choose a color after playing a Wild or +4 card.
    Ensures the player selects a valid color.
    
    Returns:
    - The chosen color.
    """
    colors = ["R", "G", "B", "Y"]
    color = input("Choose a color (R G B Y): ").strip().upper()
    while color not in colors:
        print("Invalid color choice. Please choose again.")
        color = input("Choose a color (R G B Y): ").strip().upper()
    return color

def draw_card(cards, decks, current):
    """
    Draws a card from the deck and adds it to the current player's hand.
    Args:
    - cards: The remaining deck.
    - decks: The list of player decks.
    - current: The current player index.
    
    Returns:
    - The drawn card.
    """
    draw = choice(cards)
    cards.remove(draw)
    decks[current].append(draw)
    return draw

def can_play_card(play, game, penalty):
    """
    Checks if the card can be played based on the current top card and any penalties.
    Args:
    - play: The card the player wants to play.
    - game: The current game state (played cards).
    - penalty: The current penalty stack.
    
    Returns:
    - True if the card can be played, False otherwise.
    """
    return (play in ["+4", "WC"] or play[0] == game[-1][0] or play[-1] == game[-1][-1])

def player_turn(decks, cards, game, penalty, turn, direction):
    """
    Handles the player's turn, allowing them to play a card or draw if no playable cards are available.
    Args:
    - decks: The list of player decks.
    - cards: The remaining deck.
    - game: The current game state (played cards).
    - penalty: The current penalty stack.
    - turn: The current turn index.
    - direction: The direction of play (1 for clockwise, -1 for counterclockwise).
    
    Returns:
    - Updated penalty, turn, and direction values.
    """
    current = turn % len(decks)
    print(f"\nYour turn! Top card on the pile: {game[-1]}")
    print(f"Your hand: {decks[current]}")
    
    playable = [card for card in decks[current] if can_play_card(card, game, penalty)]
    
    if playable:
        print(f"Playable cards in your hand: {playable}")
        play = input("Choose a card to play (or D to draw): ").strip().upper()
        while play == "D":
            print("You have playable cards. You must play a card.")
            play = input("Choose a card to play: ").strip().upper()
    else:
        play = "D"

    if play == "D":
        draw = draw_card(cards, decks, current)
        print(f"You drew: {draw}")
        print(f"Your updated hand: {decks[current]}")
        sleep(1)  # Add a short delay to simulate drawing a card
        
        playable = [card for card in decks[current] if can_play_card(card, game, penalty)]
        if playable:
            print(f"Now you have playable cards: {playable}")
            play = input("Choose a card to play: ").strip().upper()
        else:
            print("You still cannot play any card. Your turn is skipped.")
            return penalty, turn + 1, direction
        
    return play_card(play, decks, game, penalty, turn, direction, current)

def computer_turn(decks, cards, game, penalty, turn, direction):
    """
    Handles the computer's turn, allowing it to play a card or draw if no playable cards are available.
    Args:
    - decks: The list of player decks.
    - cards: The remaining deck.
    - game: The current game state (played cards).
    - penalty: The current penalty stack.
    - turn: The current turn index.
    - direction: The direction of play (1 for clockwise, -1 for counterclockwise).
    
    Returns:
    - Updated penalty, turn, and direction values.
    """
    current = turn % len(decks)
    print(f"\nComputer's turn. Top card on the pile: {game[-1]}")
    sleep(1)  # Short delay to simulate computer thinking
    
    playable = [card for card in decks[current] if can_play_card(card, game, penalty)]
    
    if not playable:
        draw = draw_card(cards, decks, current)
        print("Computer draws a card")
        sleep(1)  # Add a short delay to simulate drawing a card
        
        playable = [card for card in decks[current] if can_play_card(card, game, penalty)]
        if not playable:
            print("Computer still cannot play. Its turn is skipped.")
            return penalty, turn + 1, direction
    
    play = choice(playable)
    print(f"Computer plays: {play}")
    sleep(1)  # Short delay to simulate computer playing a card
    return play_card(play, decks, game, penalty, turn, direction, current, is_computer=True)

def play_card(play, decks, game, penalty, turn, direction, current, is_computer=False):
    """
    Processes the chosen card, updating the game state, handling special cards, and determining the next turn.
    Args:
    - play: The card to be played.
    - decks: The list of player decks.
    - game: The current game state (played cards).
    - penalty: The current penalty stack.
    - turn: The current turn index.
    - direction: The direction of play (1 for clockwise, -1 for counterclockwise).
    - current: The index of the current player.
    - is_computer: Flag indicating if the current player is the computer.
    
    Returns:
    - Updated penalty, turn, and direction values.
    """
    if play not in decks[current]:
        if not is_computer:
            print("You don't have that card in your hand.")
        return penalty, turn, direction
    
    if not can_play_card(play, game, penalty):
        if not is_computer:
            print("You cannot play that card.")
        return penalty, turn, direction
    
    decks[current].remove(play)
    game.append(play)

    if play.startswith("WC") or play.startswith("+4"):
        color = choice(["R", "G", "B", "Y"]) if is_computer else choose_color()
        game.append(color)
        print(f"{'Computer' if is_computer else 'You'} chose the color: {color}")
        sleep(1)  # Short delay to simulate color selection
    
    if play.startswith("+4"):
        penalty += 4
    
    elif play.startswith("+2"):
        penalty += 2
    
    elif play.startswith("S"):
        turn += direction
    
    elif play.startswith("R"):
        direction *= -1
    
    return penalty, turn + 1, direction

def check_winner(decks):
    """
    Checks if there is a winner (i.e., a player with no cards left).
    Args:
    - decks: The list of player decks.
    
    Returns:
    - True if there is a winner, False otherwise.
    """
    if not decks[0]:
        print("Congratulations! You won the game!")
        return True
    elif not decks[1]:
        print("The computer has won the game!")
        return True
    return False

def main():
    """Main game loop"""
    print("Welcome to UNO vs Computer!")
    sleep(0.5)

    cards = initialize_deck()
    decks = deal_cards(cards)
    game = start_game(cards)

    penalty = 0
    turn = 0
    direction = 1

    while True:
        if check_winner(decks):
            break
        
        if turn % len(decks) == 0:
            penalty, turn, direction = player_turn(decks, cards, game, penalty, turn, direction)
        else:
            penalty, turn, direction = computer_turn(decks, cards, game, penalty, turn, direction)
        
        sleep(1)  # Short delay between turns for better game pacing
    print("Thanks for playing!")

if __name__ == '__main__':
    main()

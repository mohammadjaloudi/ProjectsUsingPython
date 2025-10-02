def win():
    comb = [(0, 3, 6), (1, 4, 7), (2, 5, 8),(0, 1, 2), (3, 4, 5), (6, 7, 8),(0, 4, 8), (2, 4, 6)]
    return any(game[a] == game[b] == game[c] for a, b, c in comb)

def valid(pos):
    return not played[pos]

def print_game():
    print("\n".join([" ".join(map(str, game[i:i+3])) for i in range(0, 9, 3)]))

def reset_game():
    global game, played
    game = list(range(1, 10))
    played = [False] * 9

reset_game()
play = {0: 'X', 1: 'O'}

while True:
    new_game = input("Do you want to start a new game? (y/n): ").strip().upper()
    
    if new_game == "N":
        print("Thanks for playing!")
        break
    elif new_game == "Y":
        reset_game()
        won = False
        
        for i in range(9):
            print("Current game:")
            print_game()
            while True:
                try:
                    pos = int(input(f"Player {play[i % 2]}, enter position: ")) - 1
                    if 0 <= pos < 9 and valid(pos):
                        game[pos] = play[i % 2]
                        played[pos] = True
                        break
                    else:
                        print("Invalid position, try again.")
                except ValueError:
                    print("Please enter a valid number.")
            
            if win():
                print_game()
                print(f"Player {play[i % 2]} wins!")
                won = True
                break
        
        if not won:
            print("It's a draw!")
    else:
        print("Invalid choice, please enter 'y' or 'n'.")

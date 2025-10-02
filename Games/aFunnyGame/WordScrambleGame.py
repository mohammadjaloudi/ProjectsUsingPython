from random import choice, randint
from string import ascii_uppercase

print("Welcome to Word Scramble Game")
words = ["SLEEP", "BED", "SCHOOL", "WORK", "HIRE", "ALERT", "YOUTUBE", "ZEBRA", "YOYO", "LIZARD"]

def init():
    chars = []
    for _ in range(randint(3, 5)):
        w = choice(words)
        chars.append(w)
    return chars

def valid(game, word, x, y, dir):
    if dir == "U":
        if x - len(word) < -1:
            return False
        for j in range(x, x - len(word), -1):
            if game[j][y] != "#":
                return False

    elif dir == "D":
        if x + len(word) > 10:
            return False
        for j in range(x, x + len(word)):
            if game[j][y] != "#":
                return False

    elif dir == "R":
        if y + len(word) > 10:
            return False
        for j in range(y, y + len(word)):
            if game[x][j] != "#":
                return False

    else:
        if y - len(word) < -1:
            return False
        for j in range(y, y - len(word), -1):
            if game[x][j] != "#":
                return False

    return True

def place_word(game, word, x, y, dir):
    k = 0
    if dir == "U":
        for j in range(x, x - len(word), -1):
            game[j][y] = word[k]
            k += 1
    elif dir == "D":
        for j in range(x, x + len(word)):
            game[j][y] = word[k]
            k += 1
    elif dir == "R":
        for j in range(y, y + len(word)):
            game[x][j] = word[k]
            k += 1
    else:
        for j in range(y, y - len(word), -1):
            game[x][j] = word[k]
            k += 1

wds = init()
win = len(wds)
game = [["#"] * 10 for _ in range(10)]

for word in wds:
    while True:
        x, y = randint(0, 9), randint(0, 9)
        dir = choice(["U", "D", "L", "R"])
        if valid(game, word, x, y, dir):
            place_word(game, word, x, y, dir)
            break

for i in range(10):
    for j in range(10):
        if game[i][j] == "#":
            game[i][j] = choice(ascii_uppercase)

for row in game:
    print(' | '.join(row))
    print("-" * 39)

print(f"Find these words: {wds}")

def correct(x1, y1, x2, y2, dir):
    if dir not in ["U", "D", "L", "R"]:
        return False

    s = ''
    
    if dir == "U":
        for i in range(x1 - 1, x2 - 1, -1):
            s += game[i][y1 - 1]

    elif dir == "D":
        for i in range(x1 - 1, x2):
            s += game[i][y1 - 1]

    elif dir == "L":
        for i in range(y1 - 1, y2 - 1, -1):
            s += game[x1 - 1][i]

    elif dir == "R":
        for i in range(y1 - 1, y2):
            s += game[x1 - 1][i]

    print(f"Checking word: {s}")
    if s in wds:
        return True
    return False

attempts = 0
while True:
    print(f"You still have: {win} words to win")
    x1, y1 = map(int, input("Enter the first position (1 - 10): ").split())
    x2, y2 = map(int, input("Enter the last position (1 - 10): ").split())
    dir = input("Enter the direction (U: up, D: down, L: left, R: right): ").strip().upper()
    if correct(x1, y1, x2, y2, dir):
        print("You are correct!")
        win -= 1
        if dir == "U":
            for i in range(x1 - 1, x2 - 2, -1):
                game[i][y1 - 1] = "$"

        elif dir == "D":
            for i in range(x1 - 1, x2):
                game[i][y1 - 1] = "$"

        elif dir == "L":
            for i in range(y1 - 1, y2 - 2, -1):
                game[x1 - 1][i] = "$"

        else:
            for i in range(y1 - 1, y2):
                game[x1 - 1][i] = "$"
        for row in game:
            print(' | '.join(row))
            print("-" * 39)
    else:
        print("Wrong!")

    attempts += 1
    if win == 0:
        print("You won :)")
        print(f"You took {attempts} attempts")
        break

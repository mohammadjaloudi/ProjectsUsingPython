from random import choice
from time import sleep
from string import ascii_uppercase

def check_g(g, word) -> int:
    if g not in ascii_uppercase or not g:
        return 3
    if len(g) > 1:
        return 0
    if g in word:
        return 2
    return 1

def check_win(cnt):
    return 1 if all(cnt) else None

def main():
    print("Welcome to the hangman game")
    sleep(1)
    print("This is a fruit name guessing game")
    sleep(1)
    words = ["APPLE", "ORANGE", "BANANA", "POTATO", "MELON", "PEACH", "GRAPES", "PEAR", "KIWI", "CHERRY"]
    word = choice(words)
    guessed = ['_' for _ in word]
    cnt = [False] * len(word)
    tries = 5
    while True:
        sleep(1)
        print(f"Guess the word: {' '.join(guessed)}. You have {tries} attempts left.")
        sleep(1)
        g = input("Guess a character: ").strip().upper()
        ok = check_g(g, word)
        match ok:
            case 0:
                print("Your guess is more than one character.")
            case 1:
                tries -= 1
                print("Your guess was wrong.")
            case 2:
                print("Your guess was correct.")
                for c in range(len(word)):
                    if word[c] == g:
                        cnt[c] = True
                guessed = ['_' if not cnt[c] else word[c] for c in range(len(word))]
            case 3:
                print("Please enter a letter.")
        
        if check_win(cnt) == 1:
            sleep(1)
            print("You won!")
            sleep(0.3)
            print(f"The word was {word}.")
            sleep(0.3)
            print(f"You guessed it in {tries} tries.")
            break
        
        if tries == 0:
            sleep(1)
            print("You lost.")
            sleep(0.3)
            print(f"Your attempts reached {tries}.")
            sleep(0.3)
            print(f"The word was: {word}.")
            break

if __name__ == '__main__':
    main()

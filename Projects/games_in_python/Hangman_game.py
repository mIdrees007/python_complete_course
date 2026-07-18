#Hangman python
from words_for_hangman_game import words
import random 

#dictionaryof key: number, touple()
hangman_art = {0: (" ",
                   " ",
                   " "),
               1: (" o ", 
                   " ", 
                   " "),
               2: (" o ",
                   " | ",
                   " "), 
               3: (" o ",
                   "/| ",
                   " "),
               4: ("  o ",
                   " /|\\",
                   " "),
               5: ("  o ",
                   " /|\\",
                   " /"),
               6: ("  o ",
                   " /|\\ ",
                   " /  \\")}

#print(hangman_art[0])
# for line in hangman_art[6]:
#     print(line)

def display_man(wrong_guesses):
    print("***************************")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("***************************")
def display_hint(hint):
    print(" ".join(hint))
def display_answers(answer):
    print(" ".join(answer))
def main():
    answer = random.choice(words)
    #print(answer)
    hint = ["-"] * len(answer)
    #print(hint)
    wrong_guesses= 0
    guessed_letters = set() #set function
    is_renning = True
    while is_renning:
        display_man(wrong_guesses)
        display_hint(hint)
        #display_answers(answer)
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input:")
            continue

        if guess in guessed_letters:
            print(f"{guess} already guessed.")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1
        if "-" not in hint:
            display_man(wrong_guesses)
            display_answers(answer)
            print("YOU WIN!")
            is_renning = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            display_answers(answer)
            print("YOU Loose!")
            is_renning = False
             # length=7, 6 guessess alowed


if __name__ == "__main__":
    main()
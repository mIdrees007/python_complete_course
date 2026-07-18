import random

lowest_num = 1
highest_num = 100

answer = random.randint(lowest_num, highest_num)
#print(answer)

guesses = 0
is_running = True

print("Python Number Guessing Game:")
print(f"Select a number between {lowest_num} and {highest_num}")

while is_running:

    guess = input("Enter your number.")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print(f"That guess {guess} is out of range.")
            print(f"Please  select a number between {lowest_num} and {highest_num}")

        elif guess < answer:
            print(f"Too low! Try again.")
        elif guess > answer:
            print(f"Too high! Try again.")
        else: 
            print(f"COORECT! The answer was {answer}")
            print(f"Number of guessess: {guesses}")
            is_running = False

    else:
        print("Invaild guess")
        print(f"Please  select a number between {lowest_num} and {highest_num}")
import random

options = ("rock", "paper", "scissors")
# player = None

# computer = random.choice(options)
running = True

while running:
    player = None

    computer = random.choice(options)
    while player not in options:
        player = input("Ente a choice (rock, paper, scissors): ")

    print(f"Player: {player}")
    print(f"Computer:{computer}")


    if player == computer:
        print(f"It's a tie!")

    elif player == "rock" and computer == "scissors":
        print("You win!")
    elif player == "paper" and computer == "rock":
        print("You win!")
    elif player == "scissors" and computer == "paper":
        print("You win!")
    else: 
        print("Youn lose!")
    #play_again = input("Play aqain?(y/n): ").lower()
    # if not play_again == "y":
    #     running = False
    if not input("Play again? (y/n):").lower() == "y":
        
        running = False

print("Thanks for playing")
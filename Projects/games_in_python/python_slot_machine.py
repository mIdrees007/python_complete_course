import random

def spin_row():
    symbols = ['🍒',  '🍉', '🍋', '🔔', '⭐']
    results = [random.choice(symbols) for symbol in range(3)]
    
    # results = []
    # for symbol in range(3):
    #     results.append(random.choice(symbols))
    return results
    

def print_row(row):
    print("*************************************")
    print(" | ".join(row))
    print("*************************************")
def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return pow(bet, 3)
        elif row[0] == '🍉':
            return pow(bet, 4)
        elif row[0] == '🍋':
            return pow(bet, 5)
        elif row[0] == '🔔':
            return pow(bet, 10)
        elif row[0] == '⭐':
            return pow(bet, 20)
    return 0
        
def main():

    balance = 100
    print("*********************************")
    print("Welcome to the python slots")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("*****************************")
    while balance > 0:
        print(f"Current balance: ${balance}")

        bet = input("Pleae, enter your bet amount:")
        if not  bet.isdigit():
            print(f"Please, ente a valid number")
            continue
        bet = int(bet)

        if bet > balance:
            print(f"Insufficient funds")
            continue
        if bet <= 0:
            print(f"Bet must be greater than 0:")
            continue
        balance -= bet
        row = spin_row()
        #print(row)
        print("SPinning..... \n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("Sorry, you lost this time. ")
        
        balance += payout

        play_again = input("Do you want to spin again? (Y/N):").upper()
        if play_again != 'Y':
            break
    print("***************************************************")
    print(f"Game over, your remaning balance is:${balance}")

if __name__ == "__main__":
    main()
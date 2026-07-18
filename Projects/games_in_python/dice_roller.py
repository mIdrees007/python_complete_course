import random

#print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
#● ┌ ─ ┐ │ └ ┘

"┌─────────┐"
"│         │"
"│         │"
"│         │"
"└─────────┘"
#9 spaces and 9 dashes

dice_art = {
    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),

    2: ("┌─────────┐",
        "│ ●       │",
        "│         │",
        "│       ● │",
        "└─────────┘"),

    3: ("┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"),

    4: ("┌─────────┐",
        "│ ●    ●  │",
        "│         │",
        "│ ●    ●  │",
        "└─────────┘"),

    5: ("┌─────────┐",
        "│ ●     ● │",
        "│    ●    │",
        "│ ●     ● │",
        "└─────────┘"),
    6: ("┌─────────┐",
        "│ ●    ●  │",
        "│ ●    ●  │",
        "│ ●    ●  │",
        "└─────────┘")

}

dice = []
total = 0
num_of_dice = int(input("How many dice?: "))


for die in range(num_of_dice):
    dice.append(random.randint(1, 6))
print(dice)

for die in range(num_of_dice):
    #dice_art.get() will get the values of each key in dice art
    for line in dice_art.get(dice[die]):
        print(line)

#printing in one line : Logic

# for line in range(5):
#     for die in dice:
#         print(dice_art.get(die)[line], end = "")
#     print()
    

for die in dice:
    total += die
print(f"Total: {total}")
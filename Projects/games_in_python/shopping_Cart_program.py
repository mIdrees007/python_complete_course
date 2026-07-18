foods = [] 
prices = []
total = 0


while True:
    food = input("ENter a food to buy (q to quit):")
    if food.lower() == "q":
        break
    else: 
        price = float(input(f"Enter the price {food}: $"))
        foods.append(food)
        prices.append(price)
print(f"-----YOU CART -------")
for food in foods:
    print(food, end = " ")

for price in prices:
    total += price
print(f"your total is: ${total}")
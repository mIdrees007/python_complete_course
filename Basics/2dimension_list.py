fruits = ["apple", "orange", "banana", "coconut"]
vegetables= ["celery", "carrots", "potatoes"]
meats = ["chicken", "fish", "trukey"]

groceries = [fruits, vegetables, meats]

print(fruits)

print(groceries)

print(groceries[0])

print(groceries[1])

print(groceries[2])

print(groceries[0][0])
print(groceries[0][1])
print(groceries[0][2])


print(groceries[1][1])

print(groceries[2][1])

for collection in groceries:
    for food in collection:
        print(food, end =" ")
    print()

    
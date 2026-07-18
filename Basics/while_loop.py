name = input("Enter the name: ")

while name == "":
    print(f"you did not enter the name")
    break

print(f"Hello, {name}")


age = int(input("Enter the age: "))

while age < 0: 
    print(f"age can't ne negative")
    age = int(input("Enter the age."))

print(f"you are {age} years old")


food  = input("Enter the food you like (q to quit):")

while not food == "q":
    print(f"you like {food}")
    food = input("Enter another food you like (q to quit):")
print(f"bye")


num  =  int(input("Enter the number between 1-10:"))

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = print(int(input("Enter the number between 1-10:")))
print(f"number is {num}")
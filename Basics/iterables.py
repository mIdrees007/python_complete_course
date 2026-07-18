# an object collection that return its elements one at a time

numbers =  [2, 2, 4, 5, 6, 3, 3]

for num in numbers:
    print(num, end = " ")
print()


for num in reversed(numbers):
    print(num, end = " - ")
print()

#touples
touples = (2, 3, 4, 5, 5, 6, 7)
for touple in touples:
    print(touple, end = " ")
print()


#set 
#not reversible
fruits = {"apple", "orange", "banana", "coconut"}
for fruit in fruits:
    print(fruit, end = " ")
print()

name = "Muhammad Idreees"
for character in name:
    print(character , end = " ")
print()


#dictionary 

my_dictionary = {"A":1, "B": 2, "C":3}
for key in my_dictionary.keys():
    print(f"{key}", end=" ")
print()

for value in my_dictionary.values():
    print(f"{value}", end = " ")
print()

for key, value in my_dictionary.items():
    print(f"{key}:{value}")
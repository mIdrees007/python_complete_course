#list
#touple
#set

fruit = "apple"
print(fruit)

fruits = ["Apple", "Orange", "Banana", "Coconut"]
print(fruits[::2])

for fruit in fruits:
    print(fruit, end = " ")
print()
#print(help(fruits))
#print(dir(fruits))
print("asb" in fruits)
fruits[0] = "asb"
print("asb" in fruits)

fruits.append("absc")
fruits.remove("asb")
fruits.insert(0, "xyz")
fruits.sort()
fruits.reverse()
#fruits.clear()
print(fruits)
print(fruits.count("absc"))
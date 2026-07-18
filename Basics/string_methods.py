name = input("Enter your full name: ")
length = len(name)
space = name.find("e")
last_space = name.rfind("e")

name = name.capitalize()
print(name.isdigit())

print(name.isalpha())

print(f"Hello, {name}!")
print(f"The length of your name is: {length} characters.")   
print(f"The first 'e' in your name is at index: {space}")
print(f"The last 'e' in your name is at index: {last_space}")
print(f"Your name in uppercase is: {name.upper()}")


phone_name = input("Enter your phone name: ")
result = phone_name.count("-")

phone_name =phone_name.replace("-", "")
print(f"Your phone name without '-' is: {phone_name}")
print(f"The number of '-' in your phone name is: {result}")

print(help(str))
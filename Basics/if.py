age = int(input("Enter your age: "))

if age < 18:
    print("You are a minor.")
elif age < 65:
    print("You are an adult.")
else:
    print("You are a senior citizen.")  


response = input("Do you want to continue? (yes/no): ")
if response.lower() == "yes":
    print("Continuing...")
else:
    print("Exiting...")

name = input("Enter your name: ")
if name:
    print(f"Hello, {name}!")
else: 
    print("You didn't enter a name.")

for_sale = True

if for_sale:
    print("This item is for sale.") 
else:   
    print("This item is not for sale.")
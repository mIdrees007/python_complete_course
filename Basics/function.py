def happy_birthyday(name, age ):
    print(f"Happy birthday to {name}.")
    print(f"You are {age} years  old!")
    print(f"Happy birthday to {name}!")
    print()


happy_birthyday("Bro", 20)
happy_birthyday("Idrees", 23)
happy_birthyday("Sadia", 24)


def display_invoice(username, amount, due_date):
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")

display_invoice("Muhammad Qasim", 43.24, "01/06")


#return statement

def add(x, y):
    z = x + y
    return z
def subtract(x, y):
    z = x - y
    return z
def multiply(x, y):
    z = x * y
    return z

def divide(x, y):
    z = x / y
    return z

print(add(1, 4))
print(subtract(4, 11))
print(multiply(4, 2))
print(divide(4, 4))

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("muhammad", "Idrees")
print(full_name)
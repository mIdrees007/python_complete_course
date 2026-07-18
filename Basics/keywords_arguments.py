# Keyword_Arguments:  argument proceeded by an identifier
#1)positional 2) default 3) keyword 4) arbitrary

def hello(greeting, title, first, last):
    print(f"{greeting} {title} {first} {last}")
#positional arguments:first
hello("Hello", "Mr.", "Muhammad", "Idrees")

hello("Hello", "Muhammad", "Idrees", "Mr. ")

#keyword_Argument
hello(title="Mr. ", first="Muhammad", greeting="Hello, ", last="Idrees")

for x in range(1, 11):
    print(x, end = " ")
    print()

print("1", "2", "3", "5", "43", sep="-")

#function to get phone number

def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"
phone_num = get_phone(country=1, area=123, first=456, last=7834)
print(phone_num)
def add(a, b):
    return a+b
print(add(34, 34))


#args--> touple
def add_num(*args):
    total = 0
    for arg in args:
        total += arg
    return total
print(add_num(1, 2, 4))


def display_name(*args):
    print(type(args))
    for arg in args:
        print(arg, end =" ")
    print()
display_name("Mr.", "Muhammad", "Idrees", "Computer Science", "Local")

#kwargs 

def print_addrees(**kwargs):
    print(type(kwargs))
    for value in kwargs.values():
        print(value, end = " ")
    print()

    for key in kwargs.keys():
        print(key, end = " ")
    print()

    for key, value in kwargs.items():
        print(f"{key}:{value}")

print_addrees(street = "123 Mianwali",
              city="Mianwali", 
              state="Punjab",
              zip="42220")

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end = " ")
    print()
    
    for value in kwargs.values():
        print(value, end = " ")
    print()

    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('cituy')} {kwargs.get('street')}, kwargs.get('zip)")



shipping_label("Mr.", "Muhammad","Idrees", "CS",
              street = "123 Mianwali",
              city="Mianwali", 
              state="Punjab",
              zip="42220",
              apt="2300")
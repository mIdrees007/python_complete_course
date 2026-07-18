from script1 import *
def favourite_drink(drink):
    print(f"Your favourite drink is {drink}")
def main():
    print("This is script2")
    favourite_food("Pizza")
    favourite_drink("Cofee")

if __name__ == '__main__':
    main()
#print(__name__)
user_name = input("Enter your name: ")



if len(user_name) > 18:
    print(f"your name is too long, {user_name}. Please enter a shorter name")
elif not (user_name.find(" ") == -1):
    print(f"your name contains spaces, {user_name}. Please enter a name without spaces")

elif not user_name.isalpha():
    print(f"user name {user_name} can't contain numbers")

else: 
    print(f"Hello, {user_name}!")


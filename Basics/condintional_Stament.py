number  = -6
a = 10
b = 5

print("positive") if number > 0 else print("negative") if number < 0 else print("zero")

result = "Even" if number % 2 == 0 else "Odd"
print(result)

max_value = a if a > b else b
print(f"The maximum value is: {max_value}")
min_value = a if a < b else b
print(f"The minimum value is: {min_value}")

age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"The person is an {status}.")

temp = 25
weather = "Hot" if temp > 30 else "Warm" if temp > 20 else "Cold"
print(f"The weather is {weather}.")

user_roll= "admren"

access_level = "Full Access" if user_roll == "admin" else "Limited Access"
print(f"The user has {access_level}.")

num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

if operator == "+":
    result = num1 + num2
    print(f"The result is: {result}")
elif operator == "-":
    result = num1 - num2
    print(f"The result is: {result}")
elif operator == "*":
    result = num1 * num2
    print(f"The result is: {result}")
elif operator == "/":
    result = num1 / num2
    print(f"The result is: {round(result, 3)}")
else:
    print(f"Invalid operator: {operator}")


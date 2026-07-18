unit = input("Enter the unit (C or F): ")
#toperator = input("Enter an operator (+, -, *, /): ")Cemp = float(input("Enter the temperature: "))  

if unit == "C":
    celsius = float(input("Enter the temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")
elif unit == "F":   
    fahrenheit = float(input("Enter the temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")
else:
    print("Invalid unit. Please enter 'C' or 'F'.")
principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = float(input("Enter the principle amount: "))
    if principle <= 0:
        print(f"Principle can't be less than zero .")
#print(principle)
while rate <= 0:
    rate = float(input("Enter the interest rate amount: "))
    if rate <= 0:
        print(f"Interest rate can't be less than or equal to zero.")
while time <= 0:
    time = int(input("Enter the time in years: "))
    if time <= 0:
        print(f"Time can't be less than or equal to zero.")
print(principle)
print(rate)
print(time)

total = principle * pow((1 +rate /100), time) 

print(f"Balance after {time} year/s : ${total:.2f}")

#accepting zero values
principle1 = 0
rate1 = 0
time1 = 0
while True:
    principle = float(input("Enter the principle amount: "))
    if principle < 0:
        print(f"Principle can't be less than zero .")
    else:
        break
#print(principle)
while True:
    rate = float(input("Enter the interest rate amount: "))
    if rate < 0:
        print(f"Interest rate can't be less than  zero.")
    else:
        break
while True:
    time = int(input("Enter the time in years: "))
    if time < 0:
        print(f"Time can't be less than or equal to zero.")
    else:
        break
print(principle1)
print(rate1)
print(time1)

total1 = principle1 * pow((1 +rate1 /100), time1) 

print(f"Balance after {time1}year/s : ${total1:.2f}")
import time

my_time = int(input("Enter the time in seconds:"))

for x in range(0, my_time):
    print(x, end = " ")
    time.sleep(1)
    
print()

print(f"times up ")

for x in reversed(range(0, my_time)):
    print(x, end = " ")
    time.sleep(1)
print()

for x in range(my_time, 0, -1):
    seconds = x % 60
    minutes = int(x /60)
    hours = int(x /3600)
    print(f"{hours}:{minutes:02}:{seconds:02}")
    time.sleep(1)
print("times up")




for x in range(1, 11):
    print(x, end =" ")

print()
for x in reversed(range(1, 11)):
    print(x, end = " ")
print()
print("HAPPY NEW Year")


credit_number = "1234-5678-9012-3456"

for x in credit_number:
    print(x, end = " ")

print()
for x in range(1, 21):
    if x == 13:
        continue
    else:
        print(x, end = " ")

print()
for x in range(1, 21):
    if x == 13:
        break
    else:
        print(x, end = " ")
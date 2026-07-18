word = "Apple"

letter = input("Guess a letter in the secrect word:")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found.")

if letter not in word:
    print(f"There is not a {letter}")
else:
    print(f"{letter} was  found.")

students = {"Idrees", "Adeel", "Waqar", "Amjad"}

student = input("Enter the name of the student:  ")

if student in students:
    print(f"{student} found in the {students} list")
else:
    print(f"{student} not found in {students} list.")

grades = {"Sandy":"A", "Idrees":"A", "Adeel":"D"}
student = input("Enter the name of a student:")

if student in grades:
    print(f"{student}'s grade is {grades[student]}.")
else:
    print(f"{student} was not found in {grades}.")


email = "idreesgmail.com"

if "@" in email and "." in email:
    print(f"Email {email} is valid.")
else:
    print(f"Email {email} is not valid.")

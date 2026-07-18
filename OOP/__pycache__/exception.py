#EXECPTION: AN event that interrupts the flow of a program
#(ZERO DIVISION ERROR, TYPEERROR, VALUEERROR)
#   1) TRY --> 2) EXCEPT --> 3) FINALLY

#ZeroDivisionError 1/0
#TypeError 1+"1"
#ValueError int("pizza")

# numer = int(input("Enter a number."))
# print(1/numer)

#to avoid those erros use try block:try
try:
    numer = int(input("Enter a number."))
    print(1/numer)

except ZeroDivisionError:
    print(f"You can't divide by zero IDIOT!")

except ValueError:
    print("Enter only numbers pleae!")

#exception excepts all excepts
except Exception:
    print("Something went wrong!")

#finally block:always executes, regardless of exception or not
#usually used for any clean up.
finally:
    print("Do some clean up here.")
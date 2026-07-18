credit_numer = "1234-5678-9012-3456"
#start:end:step

print(credit_numer[5])

print(credit_numer[0:4])

print(credit_numer[:7])

print(credit_numer[5:9])

print(credit_numer[5:])

print(credit_numer[-4])

print(credit_numer[::4])




last_digits = credit_numer[-4:]
print(f" XXXX-XXXX-XXXX-{last_digits}")

#reverse 

credit_numer = credit_numer[::-1]
print(credit_numer)
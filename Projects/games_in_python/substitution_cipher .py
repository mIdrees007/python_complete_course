import random
import string

#chars = string.whitespace + string.punctuation + string.digits + string.ascii_letters
chars = " " + string.punctuation + string.digits + string.ascii_letters
#print(chars)

chars = list(chars)
#print(f"chars:{chars}")

key = chars.copy()
#shuffle the key
random.shuffle(key)
#print(f"Key:{key}")


#ENCRIPT 

plain_text = input("Enterh a message to encrypt:")
cipher_message = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_message += key[index]

print(f"Orignal message: {plain_text}")
print(f"Encrypted message: {cipher_message}")
#Decrypt

plain_text = ""
cipher_message = input("Enterh a message to decrypt:")

for letter in cipher_message:
    index = key.index(letter)
    plain_text += chars[index]
print(f"Encrypted message: {cipher_message}")

print(f"Orignal message: {plain_text}")


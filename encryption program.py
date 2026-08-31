import random
import string
chars=" "+string.punctuation+string.digits+string.ascii_letters
chars=list(chars)
key=chars.copy()
random.shuffle(key)
plain_text=input("enter a message you want to encrypt: ")
cipher_text=""
#encrypt
for letter in plain_text:
    index=chars.index(letter)
    cipher_text+=key[index]
print(f"plaintext: {plain_text}")
print(f"ciphertext: {cipher_text}")
cipher_text=input("enter a message you want to decrypt: ")
plain_text=""
#decrypt
for letter in cipher_text:
    index=key.index(letter)
    plain_text+=chars[index]
print(f"ciphertext: {cipher_text}")
print(f"original message is: {plain_text}")


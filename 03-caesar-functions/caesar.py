ALPHABET_SIZE = 26

# if you need your functions to do completely diferent things ->
# - define seperate function
#
# if you need the same function run with different data ->
# - call the same function multiple times 

#==============================================================
# encryption and decryption with function
#==============================================================

def shift_char(character: str, key: int) -> str:
    
        # check whether the character is an uppercase letter (A-Z)
        if "A" <= character <= "Z":
            shifted = ord(character) + key
            if shifted > ord("Z"):
                shifted -= ALPHABET_SIZE

            if shifted < ord("A"):
                 shifted += ALPHABET_SIZE

            return chr(shifted) 

        # check whether the character is an lowercase letter (a-z)
        elif  "a" <= character <= "z": 
            shifted = ord(character) + key
            if shifted > ord("z"):
                shifted -= ALPHABET_SIZE

            if shifted < ord("a"):
                 shifted += ALPHABET_SIZE

            return chr(shifted)

        # unchanged non-alphabetic characters
        else:
            return character

#===========================================
# encrypt function
#===========================================
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext

#===========================================
# decrypt function
#===========================================
def decrypt(ciphertext: str, key: int) -> str:
     return encrypt(ciphertext, -key)

#===========================================
# read a message and a key
#===========================================
message: str = input("Message: ")
key: int = int(input("Key: "))

#===========================================
# print encrypted message
#===========================================
ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

#===========================================
# print decrypted message
#===========================================
plaintext:str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

#===========================================
# check if the message equals the plaintext
#===========================================
assert message == plaintext, "The encryption-decryption doesn't close"

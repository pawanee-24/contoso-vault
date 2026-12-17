
# if you need your functions to do completely different things ->
# - define separate function
#
# if you need the same function run with different data ->
# - call the same function multiple times 

ALPHABET_SIZE: int = 26
#==============================================================
# encryption and decryption with function
#==============================================================

def shift_char(character: str, key: int) -> str:
    
    # Unchanged non-alphabetic characters
    if not character.isalpha():
        return character

    # Determine the ASCII value based on the character's case
    base_value: int

    if character.isupper():
        base_value = ord("A")
    else:
        base_value = ord("a")

    # shift the character within the alphabet
    position: int = ord(character) - base_value
    shifted_position: int = (position + key) % ALPHABET_SIZE
    shifted_character: str = chr(base_value + shifted_position)

    return shifted_character
    
   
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

#===========================================
# count letters function
#===========================================
def count_letters(message: str) -> int:
    count_value: int = 0

    for character in message:
        if character.isalpha():
            count_value += 1
    return count_value   

#===========================================
# read a message
#===========================================
message: str = input("Message: ")

#===========================================
# print count
#===========================================
count: int = count_letters(message)
print("Letters: ",count)
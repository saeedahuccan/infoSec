def encrypt_message(message,key):
    result = " "
    for item in message:
        if item.isalpha():
            if item.isupper():
                base = ord('A')
                calculated_base = ord(item) - base
                new_position = calculated_base + key % 26
                result += chr(new_position + base)
            else:
                base = ord('a')
                calculated_base = ord(item) - base
                new_position = calculated_base + key % 26
                result += chr(new_position + base)
        else:
            result += item
    return result

def decrypt_message(encrypt_message , key):
    result = encrypt_message(encrypt_message(-1* key) )
    return result 
message = input("Enter your message :")
key = int(input( "Enter the key : "))
encrypted = encrypt_message(message , key)
print("encrypted msg : ", encrypted)
decrypted = decrypt_message(encrypted,key)
print("decrpted msg :",decrypted)
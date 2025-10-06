# this is simple code for encryption and decryption using Atbash cipher 
# this is the encryption method which will encrypt our text 
def encrptData(text ):
    result = " "
    for letter in text:
        if letter.isalpha():
            if letter.isupper():
                
                
                result += chr((ord ('A') + ord( 'Z')) - ord(letter)) # 65 + 90 = 155  -  letter 
                
            else: 
                result += chr((ord('a') + ord('z')) - ord( letter)) # 97  + 122 =219 - letter
        else:
            result += letter
    return result 

#encryption process

message = input("Enter text : ")      

encrpted= encrptData(message)   

print ("Encrypted text :  " , encrpted)       
#decryption process

decrypted = encrptData(encrpted)

decrypted = encrptData(encrpted)
decrypted = encrptData(encrpted)
print ("Decrypted text :" , decrypted)

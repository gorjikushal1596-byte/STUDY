alphabets=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'] 
def encrypt(plain_text,shift_key):#hello
    cipher_text=""
    for char in plain_text:
        if char in alphabets:
            position=alphabets.index(char)
            new_position=(position+shift_key)%26
            cipher_text+=alphabets[new_position]
        else:
            cipher_text+=char    
    print(f"Encrypted text: {cipher_text}")

def decrypt(cipher_text,shift_key):
    plain_text=""
    for char in cipher_text:
        if char in alphabets:
            position=alphabets.index(char)
            new_position=(position-shift_key)%26
            plain_text+=alphabets[new_position]
        else:
            plain_text+=char
    print(f"Decrypted text: {plain_text}")

wanna_end=False
while not wanna_end:
    what_to_do=input("What would you like to do?(encrypt/decrypt):").lower()
    text=input("Enter the text:")
    shift=int(input("Enter the shift number:"))
    if what_to_do == "encrypt":
        encrypt(plain_text=text,shift_key=shift)
    elif what_to_do == "decrypt":
        decrypt(cipher_text=text,shift_key=shift)
    play_again=input("Do you want to play again? (yes/no):").lower()
    if play_again == "no":
        wanna_end=True
        print("Thank you for using the Caesar Cipher program!")

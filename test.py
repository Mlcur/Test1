def menu():
    print("-------------------\n", "Binary Encryption\n" + "-------------------\n", "Write 'help' for additional information\n" + "-------------------")
menu()

while(True):
    # Reseting variables
    binary = ""
    Decrypt_t = ""
    binary_fconvert = ""
    binary_convert = ""
    Encrypt_Or_Decrypt = input("\nDo you want to encrypt or decrypt[E/D]: ").lower()
    if Encrypt_Or_Decrypt == "e":
        #func for encryption
        text = input()
        for i in text:
            ascii = ord(i)
            binary += f'{ascii:b}'
            binary += " "
        print("\n" + binary)
    elif Encrypt_Or_Decrypt == "d":
        #func for decryption
        text = input()
        text_list = text.split()
        for j in text_list:
            binary_fconvert = int(j, 2)
            Decrypt_t += chr(binary_fconvert)
        print("\n" + Decrypt_t)

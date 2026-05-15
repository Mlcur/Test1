
while(True):
    binary = ""
    Decrypt_t = ""
    binary_fconvert = ""
    binary_convert = ""
    text = input()

    #func for encryption
    for i in text:
        ascii = ord(i)
        binary += f'{ascii:b}'
        binary += " "
    print(binary)


    #func for decryption
    binary_convert = binary.split(" ")
    for i in binary_convert:
        if i == "":
            continue
        binary_fconvert = int(i, 2)
        Decrypt_t += chr(binary_fconvert)
    print(Decrypt_t)

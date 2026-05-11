
while(True):
    binary = ""

    text = input()
    for i in text:
        ascii = ord(i)
        binary_tmp = f'{ascii:b}'
        binary += binary_tmp
        binary += " "
    print(binary)
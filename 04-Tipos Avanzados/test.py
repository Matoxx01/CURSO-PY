list = [('c', 1), ('e', 1), ('f', 1), ('g', 1), ('h', 1), ('i', 1), ('l', 2), ('o', 2), ('r', 1), ('t', 1)]

for key, value in list:
    frase = ""
    frase += f"Letra: {key.upper()}, Cantidad: {value}\n"
    print(frase)
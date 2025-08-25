buscar = 10

for numero in range(5):
    print(numero)
    if numero == buscar:
        print("Se ha encontrado el numero: ", buscar)
        break
else:
    print("No se encontro el numero: ", buscar)
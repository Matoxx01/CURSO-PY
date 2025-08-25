import os

os.system('cls')

pila = []

pila.append(1)
pila.append(2)
pila.append(3)

print(pila)

# A 'ultimoElemento' se le asigna el valor del último elemento de la pila
# y luego se elimina de la pila
ultimoElemento = pila.pop()  # Elimina el último elemento, es este caso 3

print(ultimoElemento)

print(pila)

print(pila[-1])

while pila:
    if pila != []:
        print("La pila no está vacía: ", pila)
        pila.pop()
        if pila == []:
            print("La pila está vacía")
            break
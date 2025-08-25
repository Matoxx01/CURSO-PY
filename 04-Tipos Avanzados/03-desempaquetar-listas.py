import os

os.system('cls')

numeros = list(range(1, 10))

# Mala forma
# primero = numeros[0]
# segundo = numeros[1]
# tercero = numeros[2]

# Buena forma
# primero, segundo, tercero = numeros 

# print(primero, segundo, tercero)

primero, *otros, ultimo = numeros # {otros} seria el resto de la lista [1, 2, 3, 4, 5, 6, 7, 8]

print(primero, otros, ultimo)
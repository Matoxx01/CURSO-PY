import os
import time

os.system("cls")

# Las tuplas son similares a las listas, pero son inmutables
# Esto significa que no se pueden modificar una vez creadas
# Se diferencian de las listas con PARENTESIS y se pueden 
# crear de varias formas
numeros = (1, 2, 3)  + (4, 5, 6)

print(numeros)

# Tambien se pueden crear tuplas con la función tuple()
punto = tuple([1, 2, 3])

print(punto)
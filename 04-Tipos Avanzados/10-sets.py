import os

os.system('cls')

# set significa grupo o conjunto

primer = {1, 2, 2, 3, 4}
segundo = [3, 4, 5]
segundo = set(segundo)  # Convertir la lista a un conjunto

primer.add(5)  # Agregar un elemento al conjunto
primer.remove(4)  # Eliminar un elemento del conjunto

# Se concatenan los conjuntos
print(primer | segundo)

# Intersección de conjuntos
print(primer & segundo)

# Diferencia de conjuntos
print(primer - segundo)

# Diferencia simétrica de conjuntos
print(primer ^ segundo)
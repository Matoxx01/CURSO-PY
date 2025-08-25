import random
import os

os.system('cls')

numeros = [random.randint(1, 100) for _ in range(50)] # Da 50 numeros aleatorios entre 1 y 100

print(f"Numeros en desorden:", numeros)

print(""
"")

numeros.sort() # Funcion que ordena la lista en sentido ascendente

print(f"Numeros ordenados:", numeros)

print(""
"")

numeros.sort(reverse=True) # Ordena la lista en sentido descendente

print(f"Numeros ordenados en sentido opuesto:", numeros)

print(""
"")

numeros2 = sorted(numeros, reverse=True) # Ordena la lista en sin afectar a la original

print(f"Numeros ordenados con 'sorted()':", numeros2)

print(""
"")

usuarios = [
    [4, "Pepe"],
    [2, "Juan"],
    [1, "Maria"],
    [3, "Ana"]
]

def ordena(x):
    return x[1]

usuarios.sort(key=ordena) # Ordena la lista de usuarios por el segundo elemento de cada sublista (el nombre)

print(f"Usuarios en orden:", usuarios)

usuarios2 = [
    [4, "Pepe"],
    [2, "Juan"],
    [1, "Maria"],
    [3, "Ana"]
]

usuarios2.sort(key=lambda el:el[1]) # Ordena la lista de usuarios por el segundo elemento de cada sublista (el nombre) usando una funcion lambda

print(f"Usuarios en orden:", usuarios2)
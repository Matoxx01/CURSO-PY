import os

def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    return resultado

# 'return' devuelve a 'resultado' como elemento
# al que se puede asignar a otro elemento,
# como a 'c'.

c = suma(1, 2, 45)
d = suma(c, 2)

os.system('cls')
print(f"c es: {c}")
print(f"d es: {d}")

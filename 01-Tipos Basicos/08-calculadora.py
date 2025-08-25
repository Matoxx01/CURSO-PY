import os

os.system('cls')
n1 = input("""Hola!
ingresa el primer numero: """)
os.system('cls')
n2 = input("Ahora el segundo: ")
os.system('cls')

n1 = int(n1)
n2 = int(n2)

suma = n1 + n2
resta = n1 - n2
multi = n1 * n2
div = n1 / n2

mensaje = f"""
Para los numeros {n1} y {n2}

El resultado de una suma es: {suma}
El resultado de una resta es: {resta}
El resultado de una multiplicaion es: {multi}
El resultado de una division es: {div}"""

print(mensaje)
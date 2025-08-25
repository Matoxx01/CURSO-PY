import os
import time

os.system('cls')
print("Bienvenido!")
time.sleep(1)
os.system('cls')
print("Para salir escribe 'salir'")
time.sleep(1)
os.system('cls')
print("Las operaciones son suma, resta, multiplicacion y division")
time.sleep(1.5)

resultado = ''
while True:
    if not resultado:
        resultado = input("Ingresa el 1er numero: ")
        if resultado.lower() == 'salir':
            os.system('cls')
            break
        resultado = int(resultado)
    op = input("Ingresa operacion: ")
    if op.lower() == "salir":
        os.system('cls')
        break
    os.system('cls')
    n2 = input("Ingresa el siguente numero: ")
    if n2.lower() == "salir":
        os.system('cls')
        break
    n2 = int(n2)

    if op.lower() == "suma":
        resultado += n2
    elif op.lower() == "resta":
        resultado -= n2
    elif op.lower() == "multiplicacion":
        resultado *= n2
    elif op.lower() == "division":
        resultado /= n2
    else:
        input('Operacion no valida...')
        os.system('cls')
        break

    print(f"El resultado es {resultado}")
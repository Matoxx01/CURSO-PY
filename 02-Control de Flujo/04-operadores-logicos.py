import os
import time

# and, or, not

# Se definen las variables
gas = True
ecendido = True
edadMinima = 18

# Se obtiene el nombre
os.system('cls')
print("Hola, bienvenido, como te llamas? ")
nombre = input()

if gas and ecendido:
    print(f"Hola {nombre}, al parecer tienes el motor encendio, apagalo porfavor.")
    time.sleep(3)
    os.system('cls')
    print("Al parecer ya esta.")
    time.sleep(1)
    os.system('cls')
    print(f"Y bueno {nombre}, cual es tu edad? ")
    edad = int(input())
    os.system('cls')
    time.sleep(2)
else:
    print("Al parecer ya esta todo listo para cargar.")
    time.sleep(1)
    os.system('cls')
    print(f"Y bueno {nombre}, cual es tu edad? ")
    edad = int(input())
    os.system('cls')
    time.sleep(2)


# Los parentesis dan preferencia a que se 
# ejecuta primero

if edad > edadMinima:
    print(f"Perfecto {nombre}, puedes avanzar.")
else:
    print(f"Lo siento {nombre}, no puedes pasar, tienes menos de {edadMinima}.")
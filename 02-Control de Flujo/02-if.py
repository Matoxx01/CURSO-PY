import os
import time

os.system('cls')
edad = int(input("Cual es tu edad?: "))
os.system('cls')

if edad > 55:
    print("Usted tiene un descuento, pase porfavor")
    print("Puede ver la pelicula")
    time.sleep(3)
elif edad > 17:
    print("Puede ver la pelicula")
    time.sleep(3)
elif edad < 110:
    print("Verifique de nuevo su respuesta")
    time.sleep(3)
else:
    print("No puedes entrar")
    time.sleep(3)

os.system('cls')
print("Listo")
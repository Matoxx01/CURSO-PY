import os

os.system('cls')

mascotas = ["Pelusa", "Pulga", "Felipe", "Chanchito feliz"]

primero, segundo = [1, 2]

for indice, mascota in enumerate(mascotas):
    print(indice, mascota) # Se llama directamente al indice y a la mascota

for mascota in enumerate(mascotas):
    print(mascota) # Se llama a mascota como 'tupla' *()*
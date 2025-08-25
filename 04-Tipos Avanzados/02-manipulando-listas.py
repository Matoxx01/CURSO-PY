import os

os.system('cls')

mascotas = ["Wolfgang", "Pelusa", "Pulga", "Copito"]

# Imprimir la 1ra mascota
print(mascotas[0])

# Reemplazar la 1ra mascota por "Bicho" (La renombra)
mascotas[0] = "Bicho"

print(mascotas)

# Imprimir la 1ra mascota nuevamente (debería ser "Bicho")
print(mascotas[0])

# Imprimir la lista completa de mascotas desde la 2da mascota en adelante
print(mascotas[1:])
import os

os.system("cls")

mascotas = [
    "Wolfgang", 
    "Pelusa", 
    "Pulga", 
    "Felipe",
    "Pulga",
    "Chanchito feliz"
]

mascotas.insert(1, "Melvin") # Se agrega "Melvin" en la posicion 1 de la lista

mascotas.append("Pulga") # Esto para asegurar que el for si borra todas las ocurrencias de "Pulga"
mascotas.append("Pulga")


mascotas.append("Chanchito triste") # Se agrega "Chanchito triste" al final de la lista

print(f"Hay", mascotas.count("Pulga"), "veces 'Pulga' en la lista")

# mascotas.remove("Pulga") # Se elimina la ultima ocurrencia de "Pulga" en la lista

count = mascotas.count("Pulga")

mascotas.pop(1) # Se elimina el elemento en la posicion 1 de la lista

del mascotas[0] # Se elimina el elemento en la posicion 0 de la lista

if count != 0:
    for i in range(count):
        mascotas.remove("Pulga")
        count == mascotas.count("Pulga")
        print(f"Hay", mascotas.count("Pulga"), "veces 'Pulga' en la lista")

print(mascotas)

mascotas.clear() # Se eliminan todos los elementos de la lista

print(mascotas)
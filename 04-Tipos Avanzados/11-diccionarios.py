import os

os.system('cls')

punto = { "x": 25, "y": 50 }
 
print(punto)
print("x: ", punto["x"])
print("y: ", punto["y"])

punto["z"] = 45

if "lala" in punto:
    print("lala está en el diccionario: ", punto["lala"])

# Agregar un nuevo elemento al diccionario, pero
# no se guarda 
print("lala: ", punto.get("lala", 97))

del punto["x"]

del(punto["y"])

print(punto)

punto ["x"] = 25

for valor in punto:
    print(valor, ":", punto[valor])

for valor in punto.items():
    print(valor)

for llave, valor in punto.items():
    print(llave, valor)

usuarios = [
    {"id": 1, "nombre": "Juan", "edad": 25},
    {"id": 2, "nombre": "Ana", "edad": 30},
    {"id": 3, "nombre": "Luis", "edad": 22},
    {"id": 4, "nombre": "Marta", "edad": 28}
]

for user in usuarios:
    print(f"ID: {user['id']}, Nombre: {user['nombre']}, Edad: {user['edad']}")
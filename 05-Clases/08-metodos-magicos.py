import os

os.system("cls")

class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        print(f"Se ha creado un perro llamado {self.nombre} de {self.edad} años.")

    def __del__(self):
        print(f"Guauuuuuu....... *CHOQUE* 💀")
    
    def __str__(self): # Método mágico para convertir a cadena (todos son '__****__')
        return f"Nombre: {self.nombre}, Edad: {self.edad} años"

    def habla(self):
        return f"{self.nombre} dice: ¡Guau!"
    
perro = Perro("Rex", 5)

print(perro)

del perro
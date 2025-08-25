import random
import os

os.system("cls")

class Perro:
    # Con '__init__' definimos el constructor de la clase
    def __init__(self, nombre, edad):
        self.nombre = nombre # Aqui hacemos una variable de instancia (self) que se llama 'nombre'
        self.edad = edad     # (este se obtiene al crear un objeto de la clase y ponerle el argumento [Perro("Milo", 2)])
        print(f"Se ha creado un perro llamado {self.nombre}, tiene {self.edad} años.")

    def habla(self):
        randome = random.randint(1, 5)
        if randome == 1:
            print("Guau!")
        elif randome == 2:
            print("Guau Guau!")
        elif randome == 3:
            print("Guau Guau Guau!")
        elif randome == 4:
            print("Guau Guau, Guau Guau Guau!")
        else:
            print("Grrrr, Guau!")

milo = Perro("Milo", 2)

firulais = Perro("Firulais", 5)

milo.habla()  # Llamamos al método 'habla' del objeto milo

firulais.habla()  # Llamamos al método 'habla' del objeto firulais

print(f"Saluda a {milo.nombre} y a {firulais.nombre}")
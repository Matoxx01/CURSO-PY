import random
import os

os.system("cls")

class Perro:
    patas = 4
    
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        if self.edad > 0.09 and self.edad < 1.0:
            print(f"Se ha creado un perro llamado {self.nombre}, tiene {int(self.edad * 10)} meses.")
        elif self.edad == 1:
            print(f"Se ha creado un perro llamado {self.nombre}, tiene {self.edad} año.")
        elif self.edad > 0:
            print(f"Se ha creado un perro llamado {self.nombre}, tiene {self.edad} años.")
        else:
            print(f"Se ha creado un perro llamado {self.nombre}, tiene {int(self.edad * 10)} mes.")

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

    @classmethod # Método de clase (Es una funcion default de 'Perro' esta se ejecuta sin la necesidad de poner un atributo)
    def caminar(cls):
        print(f"El perro camina con sus {cls.patas} patas.")

    @classmethod
    def factory(cls):
        return cls("Perro por defecto", 0.5) # Factory Method

milo = Perro("Milo", 1)

firulais = Perro("Firulais", 0.2)

milo.habla()

firulais.habla()

Perro.caminar()

print(f"Saluda a {milo.nombre} y a {firulais.nombre}")
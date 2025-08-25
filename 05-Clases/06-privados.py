import random
import os

os.system("cls")

def getRandomAnimalOld():
    opciones = [round(x * 0.1, 1) for x in range(1, 10)] + list(range(1, 18))
    return random.choice(opciones)

class Perro:
    
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.edad = edad
        if self.edad == 0.1:
            print(f"Se ha creado un perro llamado {self.__nombre}, tiene {int(self.edad * 10)} mes.")
        elif self.edad > 0.09 and self.edad < 1.0:
            print(f"Se ha creado un perro llamado {self.__nombre}, tiene {int(self.edad * 10)} meses.")
        elif self.edad == 1:
            print(f"Se ha creado un perro llamado {self.__nombre}, tiene {self.edad} año.")
        elif self.edad > 0:
            print(f"Se ha creado un perro llamado {self.__nombre}, tiene {self.edad} años.")

    def talk(self):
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

    # Método de clase (Es una funcion default de 'Perro' esta se ejecuta sin la necesidad de poner un atributo)
    @classmethod
    def walk(cls):
        print(f"El perro camina con sus patas.")

    def giveName(self):
        return self.__nombre
    
    def setName(self, nombre):
        if isinstance(nombre, str) and len(nombre) > 0:
            self.__nombre = nombre
        else:
            print("El nombre dado es un campo vacio.")

    @classmethod
    def factory(cls): # Factory Method
        for _ in range(10):
            edad = getRandomAnimalOld()
            return cls("<Perro por defecto>", edad)
    
perro1 = Perro("Firulais", 0.1)

perro1.__nombre = "Rex"  # Esto NO cambiará el nombre porque es un atributo privado

print("Tu perro se llama: ", perro1.giveName())

perro1._Perro__nombre = "Rex"  # Esto SI cambiará el nombre

print("Tu perro se llama: ", perro1.giveName())

perro1.talk()

print(perro1.__dict__)
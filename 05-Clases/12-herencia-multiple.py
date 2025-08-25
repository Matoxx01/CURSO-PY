import os

os.system('cls')

class Caminador():
    def caminar(self):
        print("Camina")

class Volador():
    def volar(self):
        print("Volando")

class Nadador():
    def nadar(self):
        print("Nadando")

class Animal:
    def comer(self):
        print("Comiendo")

    def pasear(self):
        print("Paseando animal")

class Perro:
    def pasear(self):
        print("Paseando perro")

# Se privilegia a la 1ra clase escrita (Perro)
class Chanchito(Perro, Animal):
    def programar(self):
        print("Programando")

chanchito = Chanchito()

chanchito.pasear()
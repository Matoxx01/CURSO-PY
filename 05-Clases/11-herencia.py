class Animal:
    def comer(self):
        print("Comiendo")

class Perro(Animal):
    def pasear(self):
        print("Paseando")

class Chanchito(Animal):
    def programar(self):
        print("Programando")

class PerroChancho(Perro):
    def programar(self):
        print("Programando")

perro = Perro()

chancho = Chanchito()

perrochancho = PerroChancho()

perro.comer()

chancho.programar()

chancho.comer()

perrochancho.comer()

perrochancho.programar()

perrochancho.pasear()
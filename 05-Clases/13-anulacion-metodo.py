import os

os.system('cls')

class Ave:
    def __init__(self):
        self.volador = True

    def vuela(self):
        print("El ave está volando")

class Pato(Ave):
    def __init__(self):
        self.nada = True
        super().__init__() # Esto es necesario para inicializar la clase base Ave (obtener 'self.volador')

    def vuela(self):
        super().vuela() # Llama al método 'vuela' de la clase Ave
        print("El pato está volando")

pato = Pato()

pato.vuela()

print(pato.volador, pato.nada)  # Imprime los atributos 'volador' y 'nada' del pato
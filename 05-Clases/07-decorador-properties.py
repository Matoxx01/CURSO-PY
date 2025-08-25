class Perro:
    def __init__(self, nombre):
        self.nombre = nombre

    @property
    def nombre(self):
        return getattr(self, '_Perro__nombre', None)

    @nombre.setter
    def nombre(self, nombre):
        if nombre.strip():
            self.__nombre = nombre
        else:
            self.__nombre = "Sin nombre"

perro = Perro("asda")

print(perro.nombre)
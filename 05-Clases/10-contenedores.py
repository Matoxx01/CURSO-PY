import os

os.system('cls')

def money_format(numero):
    return f"${numero:,}".replace(",", ".")

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"Producto: {self.nombre} - Precio: {money_format(self.precio)}"

class Categoria:
    productos = []

    def __init__(self, nombre, productos):
        self.nombre = nombre
        self.productos = productos

    def agregar(self, producto):
        self.productos.append(producto)

    def imprimir(self):
        for producto in self.productos:
            print(producto)


pelota = Producto("Pelota", 19990)

bici = Producto("Bicicleta", 199990)

skate = Producto("Skate", 119990)

deportes = Categoria("Deportes", [pelota, bici])

deportes.agregar(skate)

deportes.imprimir()
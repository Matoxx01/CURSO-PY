class Perro:
    def habla(self): # Esto es un método de clase (no es una función)
        print("Guau Guau!")

mi_perro = Perro()

mi_perro.habla() # Llamamos al método 'habla' del objeto mi_perro

print(isinstance(mi_perro, Perro)) # Verificamos si 'mi_perro' es una instancia de la clase 'Perro'
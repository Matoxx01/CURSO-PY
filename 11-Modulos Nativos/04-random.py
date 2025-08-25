import random, os, string

os.system("cls")

lista = [1, 2, 3, 4, 5, 6, 7, 8]
lista2 = [1, 2, 3, 4, 5, 6, 7, 8]
random.shuffle(lista) # Revuelve la lista

print(
    random.random(), # N aleatorios entre 0 y 1
    random.randint(1, 10), # N aleatorio entre 1 y 10
    lista,
    random.choice(lista2), # N aleatorio dentro de una lista
    random.choices(lista2, k=3), # X cantidad (k) de nros aleatorios 
                                # dentro de una lista                  
    random.choices("asdasdasdjklasjdl", k=3)
)

def randomPass(cantidad_caracteres, cantidad=1):
    list = []
    for _ in range(cantidad):
        chars = string.ascii_letters
        digitos = string.digits
        seleccion = random.choices(chars + digitos, k=cantidad_caracteres)
        password = "".join(seleccion)
        list.append(password)
    if cantidad == 1:
        return list[0]
    return list
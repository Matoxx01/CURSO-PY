# Ejemplo de 'while'

numero = 1

while numero < 100:
    print(numero)
    numero *= 2

# El siguente comando es una iteracion
# que se repite a no ser de que el usuario
# escriba 'salir'

# .lower transforma el 'comando' 
# en minusculas antes de vereficar

comando = ""

while comando.lower != "salir":
    comando = input ("$ ")
    print(comando)

# Loop infinito

while True:
    comando = input ("$ ")
    print(comando)
    if comando.lower() == "salir":
        break
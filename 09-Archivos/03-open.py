from io import open

# escritura

# texto = "Hola Mundo"

# archivo = open("hola-mundo.txt", "w") # write
# archivo.write(texto)
# archivo.close() # Es necesario cerrar el archivo 
#                 # despues, porque si no se queda
#                 # ocupando memoria de la PC

# lectura

# archivo = open("hola-mundo.txt", "r") # read
# texto = archivo.read()
# archivo.close()
# print(texto)

# lectura como lista

# archivo = open("hola-mundo.txt", "r") # read
# texto = archivo.readlines()
# archivo.close()
# print(texto)open("hola-mundo.txt", "r")

# with open("hola-mundo.txt", "r") as archivo:
#     # Con 'with' no es necesario poner '.close()'
#     print(archivo.readlines())
#     archivo.seek(0) # 
#     for linea in archivo:
#         print(linea)

# agregar

# archivo = open("hola-mundo.txt", "a+")
# archivo.write("Chao Mundo")
# archivo.close(

# lectura y escritura

with open("hola-mundo.txt", "r+") as archivo:
    texto = archivo.readlines()
    archivo.seek(0)
    texto[0] = "Matona Loca"
    archivo.writelines(texto)
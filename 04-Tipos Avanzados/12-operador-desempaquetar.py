import os

os.system('cls')

punto1 = {"x": 19, "y": "hola"}
punto2 = {"y": 15}

nuevoPunto = {**punto1, "lala": "Hola Mundo", **punto2, "z": 100}

print(nuevoPunto)
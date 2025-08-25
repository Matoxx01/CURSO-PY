from pathlib import Path
import os

os.system("cls")

dependencias = {
    "db": "Base de Datos",
    "api": "Esto es la API",
    "graphql": "Esto es graphql"
}

path = Path()
paths = [p for p in path.iterdir() if p.is_dir()]

def load(p):
    paquete = __import__(str(p). replace("/", "."))
    try:
        paquete.init(**dependencias)
    except:
        print("El paquete no tiene funcion init")

list(map(load, paths))
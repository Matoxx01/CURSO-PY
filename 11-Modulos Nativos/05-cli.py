import sys, os
from pathlib import Path

def cli(args):
    if len(args) == 1:
        print("No hay argumentos")
        return
    if len(args) != 3:
        print("Se necesitan 2 argumentos")
        return
    
    origen = args[1]
    o = Path(origen)
    if not o.exists():
        print("No hay origen")
        return
    
    destino = args[2]
    d = Path(destino)
    if d.exists():
        print("No hay destino")
        return
    
    os.rename(str(origen), str(destino))
    print("El archivo fue renombrado con exito")

cli(sys.argv)

# El el terminar se escribe
# ´~$ python {archive_name} {output}´
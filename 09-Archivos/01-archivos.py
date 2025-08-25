from pathlib import Path
import os
from time import ctime

os.system("cls")

archivo = Path("archivo-prueba.txt")
# archivo.exists()
# archivo.rename()
# archivo.unlink()

# print(archivo.stat())

print("Acceso", ctime(archivo.stat().st_atime))
print("Creación", ctime(archivo.stat().st_ctime))
print("Modificación", ctime(archivo.stat().st_mtime))
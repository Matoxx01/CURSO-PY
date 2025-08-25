from usuarios.gestion.crud import save
from usuarios.impuestos.utilidades import payTaxes, cls, mtime
# Nunca con '*'  despues de 'import'

if __name__ != "__main__":
    print("This is the main module.")
    import usuarios.gestion.crud as acc
# Importar todo el módulo, pero se antepone acc. en cada función

from usuarios.gestion import crud as acc 
# Importar todo el módulo, pero se antepone acc. en cada función

import usuarios

# Si el archivo a importar tiene mas 
# de una palabra, tiene que separarse 
# por '_' como "palabra1_palabra2.py"

cls()
payTaxes(True)

print(__name__)
mtime(0.5)
cls()

print(usuarios.gestion.__name__)
mtime(0.5)
cls()
print(usuarios.impuestos.__package__)
mtime(0.5)
cls()
print(usuarios.gestion.__path__)
mtime(0.5)
cls()
print(usuarios.impuestos.__file__)
mtime(0.5)
cls()
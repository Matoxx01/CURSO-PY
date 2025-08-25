import os
from abc import ABC, abstractmethod  # Importamos para crear clases abstractas

os.system("cls" if os.name == "nt" else "clear")

# -------------------------
# Clase Abstracta Model
# -------------------------
# Una clase abstracta sirve como plantilla. No se puede instanciar directamente.
# Se utiliza para obligar a que las clases hijas implementen ciertos métodos o propiedades.
class Model(ABC):  # Hereda de ABC (Abstract Base Class)
    @property
    @abstractmethod
    def tabla(self):
        # Esta propiedad debe ser implementada en cualquier subclase
        pass

    @abstractmethod
    def save(self):
        pass

    @classmethod
    def searchForId(cls, _id):
        # Método de clase que puede ser llamado sin crear una instancia
        print(f"Searching with ID {_id} in DB...")

# -------------------------
# Clase Hija User
# -------------------------
# Esta clase hereda de Model y está obligada a implementar la propiedad abstracta `tabla`.
class User(Model):
    def __init__(self, name):
        # Guarda el nombre en minúsculas como valor de `_tabla`
        self._tabla = name.lower()

    @property
    def tabla(self):
        # Implementación concreta de la propiedad abstracta
        return self._tabla
    
    def save(self):
        # Implementación del método save
        print(f"Saving to table '{self.tabla}'...")

# -------------------------
# Uso de la clase User
# -------------------------
usuario = User("usuario")  # Creamos una instancia de User

usuario.save()             # Llama al método save e imprime el nombre de la tabla
User.searchForId(123)      # Llama al método de clase searchForId
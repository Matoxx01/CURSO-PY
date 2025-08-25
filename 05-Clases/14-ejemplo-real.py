import os

os.system("cls" if os.name == "nt" else "clear")

class Model():
    tabla = "noName"
    def __init__(self):
        if not self.tabla:
            print("The table name is not defined.")
    
    def save(self):
        print(f"Saving {self.tabla} in DB...")

    @classmethod
    def searchForId(self, _id):
        print(f"Searching {self.tabla} with ID {_id} in DB...")

class User(Model):
    def __init__(self, name):
        self.tabla = name.lower()

usuario = User("usuario")

usuario.save()

User.searchForId(123)
import os 

os.system('cls' if os.name == 'nt' else 'clear')

class MiError(Exception):
    "This class represents a custom error"

    def __init__(self, message, codigo):
        self.message = message
        self.codigo = codigo

    def __str__(self):
        return f"{self.codigo} - {self.message}"

def division(n=0):
    if n == 0:
        raise MiError("No se puede dividir por cero", 805)
    return 5 / n

try:
    division(0)
except MiError as e:
    print(e)
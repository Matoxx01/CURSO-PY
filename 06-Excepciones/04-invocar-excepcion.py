import os 

os.system('cls' if os.name == 'nt' else 'clear')

def division(n=0):
    if n == 0:
        raise ZeroDivisionError("No se puede dividir por cero", f"Numero: {n}")
    return 5 / n

try:
    division(0)
except ZeroDivisionError as e:
    print(f"Error: {e}")
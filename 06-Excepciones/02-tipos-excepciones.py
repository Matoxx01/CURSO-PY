import os, time

os.system('cls' if os.name == 'nt' else 'clear')

while True:
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
        n1 = int(input("Enter the first number: "))
        asdasd
    except ValueError as e: # Error de valor no valido (no es int)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Ingrese un valor que corresponda...")
        time.sleep(1)
    except NameError as e: # Error de nombre no definido
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Ocurrio un error...")
        time.sleep(1)
    
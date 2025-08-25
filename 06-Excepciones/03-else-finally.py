import os, time

os.system('cls' if os.name == 'nt' else 'clear')

while True:
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
        n1 = int(input("Enter a number (if the number is 0, you exit): "))
        if n1 == 0:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Exiting the program...")
            time.sleep(1.5)
            break
    except Exception as e: # Esto es en el caso de CUALQUIER error
                           # Si no, se cambia a except ValueError 
                           # u otro tipo de error especifico
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Put a Integer value...")
        time.sleep(1)
        
    #else: "A esto procede SOLO si no hay error"
        #os.system('cls' if os.name == 'nt' else 'clear')
        #print(f"No error found, the number is: {n1}")
        #time.sleep(2)

    finally: # Esto se ejecuta siempre, haya error o no
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Well, maybe you put a number, maybe not...")
        time.sleep(2)
def suma(*numeros):         # '*' Transforma a 'numeros' en iterable
    resultado = 0
    for numero in numeros:  # Aca, 'numero' toma el 1er valor dado 
        resultado += numero # en 'numeros', despues 'resultado' va
    print(resultado)        # sumandose con el numero dado en el 1er
                            # argumento, ahi 'resultado' ya tendria 
suma(2, 5, 7)               # otro numero, despues, al tener un 2do
suma(2, 5, 126)             # argumento, 'resultado' se suma con el
suma(54, 65, 478, 89, 85)   # 2do argumento y asi, hasta terminar
                            # con todos los argumentos.
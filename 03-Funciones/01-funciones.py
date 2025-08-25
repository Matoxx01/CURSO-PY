def hola(nombre, apellido="- Sin apellido -"): # 'nombre' seria un parametro | el " ='- Sin apellido -' " en este caso es por si no hay un segundo argumento, se reemplaze por lo que hay entre ''.
    print("Hola Mundo")
    print(f"Bienvenido {nombre} {apellido}")


hola("Fernando", "Gonzalez")
hola("Matias") # 'Matias' seria un argumento



hola(apellido="Barrios", nombre="Matias")
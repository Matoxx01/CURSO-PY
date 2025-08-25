import sqlite3

# Con with no hay que cerrar la DB ni hacer commit
# esto porque llama a una funcion magica '__exit__'
# que se encarga automaticamente de hacer el commit
# y de cerrar la DB con close

with sqlite3.connect("app.db") as con:

    cursor = con.cursor() # crea la coneccion

    cursor.execute(
        """
        CREATE TABLE if not exists usuarios
        (id INTEGER primary key, nombre VARCHAR(50));
        """
    ) # Crea la consulta
    
def consultaAunMasCompleta(query, values, archive):
    with sqlite3.connect(archive) as con:
        cursor = con.cursor()
        cursor.execute(query, values)
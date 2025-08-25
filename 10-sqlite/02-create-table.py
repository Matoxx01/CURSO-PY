import sqlite3
from faker import Faker

con = sqlite3.connect("app.db")
fake = Faker()

# con 'con' se hace la coneccion,
# y con 'cursor' se hacen las consultas

cursor = con.cursor() # crea la coneccion

cursor.execute(
    """
    CREATE TABLE if not exists usuarios
    (id INTEGER primary key, nombre VARCHAR(50));
    """
) # Crea la consulta

con.commit() # SI O SI se tiene que hacer commit

def consultaCompleta(query):
    cursor.execute(query)
    con.commit()

# for i in range(20):
#     consultaCompleta(f"INSERT INTO usuarios (nombre) VALUES ('{fake.name()}');")

con.close() # Cierra la DB
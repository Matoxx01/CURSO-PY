import sqlite3

with sqlite3.connect("app.db") as con:
    cursor = con.cursor()
    cursor.execute("INSERT INTO usuarios values(?, ?)",
                   (21, "Hola Mundo"))
    # Se hacer de esta manera para
    # evitar el SQL Injection (Hacking)
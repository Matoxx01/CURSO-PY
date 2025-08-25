import sqlite3

with sqlite3.connect("app.db") as con:
    cursor = con.cursor()
    usuarios = [
        (24, "Juanito Alcachofa"),
        (25, "Chanchito Feliz")
    ]
    cursor.executemany(
        "INSERT INTO usuarios values(?, ?)",
        usuarios)
    # Se hacer de esta manera para
    # evitar el SQL Injection (Hacking)
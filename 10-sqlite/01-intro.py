import sqlite3

con = sqlite3.connect("app.db")
con.close() # Es necesario cerrar la DB siempre
import json

from pathlib import Path

# Escribir
# productos = [
#     { "id": 1, "name": "Surfboard" },
#     { "id": 2, "name": "Bicicleta" },
#     { "id": 3, "name": "Skate" }
# ]

# data = json.dumps(productos) # Lo transforma en JSON
# Path("productos.json").write_text(data)

# Leer
data = Path("productos.json").read_text(encoding="utf-8")
productos = json.loads(data) # Carga la data
print(data)

# Modificar
productos[0]["name"] = "Chanchito Feliz"
Path("productos.json").write_text(json.dumps(productos))

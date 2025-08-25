from pathlib import Path
from zipfile import ZipFile
import os

# Escribir
# with ZipFile("comprimidos.zip", "w") as zip:
#     for path in Path().rglob("*.*"):
#         print(path)
#         if str(path) != "comprimidos.zip":
#             zip.write(path)

# Leer
extract_dir = Path("descomprimidos")  # Ruta relativa en la carpeta actual
with ZipFile("comprimidos.zip") as zip:
    info = zip.getinfo("06-comprimidos.py")
    print(
        info.file_size,
        info.compress_size
    )
    if extract_dir.exists():
        zip.extractall(extract_dir)
    else:
        os.makedirs(extract_dir, exist_ok=True)
        zip.extractall(extract_dir)
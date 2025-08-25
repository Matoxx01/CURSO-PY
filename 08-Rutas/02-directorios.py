from pathlib import Path

path = Path("a")
# path.exists()
# path.mkdir()
# path.rmdir()  
# path.rename()

archivos = [p for p in path.rglob("*.py")]
print(archivos)
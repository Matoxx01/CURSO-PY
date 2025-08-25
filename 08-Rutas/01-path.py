from pathlib import Path
import subprocess

Path(r"C:\Users\matia\Desktop\mensaje.txt").write_text("""Hola Mundo""")
print("File created successfully.")

path = Path(r"C:\Users\matia\Desktop\mensaje.txt")
path.is_file()  # Check if the path is a file
path.is_dir()   # Check if the path is a directory
path.exists()  # Check if the path exists

print(
    path.name,
    path.stem,
    path.suffix,
    path.parent,
    path.absolute(),
)

#p = path.with_name("new_file.py")  # Change the file name
#print(p)
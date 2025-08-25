import os
from collections import deque

os.system('cls')

# Ejemplo de uso de una cola (FIFO) con deque
fila = deque([1, 2])

fila.append(3)
fila.append(4)
fila.append(5)

print(fila)
fila.popleft()  # Elimina el primer elemento (1)

if not fila:
    print(fila)
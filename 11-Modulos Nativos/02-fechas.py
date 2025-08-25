import time
from datetime import datetime

# Feo de trabajar
print(time.time()) # Timestamp (Cantidad de segundos desde el
                   # 1ro de Enero de 1970) Esto es con respecto
                   # a UTC (Coordinated Universal Time) Greenwich

fecha = datetime(2025, 7, 20) # Fecha especifica
fecha2 = datetime(2025, 8, 20)

ahora = datetime.now() # Fecha actual

fechaStr = datetime.strptime("2025-01-03", "%Y-%m-%d")

print(fecha.strftime("%Y.%m.%d")) # Sirve para formatear una fecha

print(fecha < fecha2)

print(
    fecha.year,
    fecha.month,
    fecha.day,
    fecha.hour,
    fecha.minute
)
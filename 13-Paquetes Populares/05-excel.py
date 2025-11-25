import openpyxl, os

os.system("cls")

wb = openpyxl.load_workbook("planilla.xlsx")

hoja = wb.active

# wb.create_sheet("Hoja X") # Crea una hoja

hoja.title = "Nuevo titulo" # Cambia el titulo

# print(hoja.max_row, hoja.max_column) # Revisa las columnas y filas del Excel

celda = hoja["A1"]
celda.value = "Nombre Completo" # Se le cambia el contenido a A1

# print(celda.value)

celda2 = hoja.cell(row=2, column=1) 
print("\n",
    "Valor: ", celda2.value, "\n", # Valor de la celda
    "Fila: ", celda2.row, "\n", # Numero de Fila
    "Columna: ", celda2.column, "\n", # Numero de Columna
    "Coordenada: ", celda2.coordinate # Coordenada de la celda
)

for fila in range(1, hoja.max_row + 1):
    for columna in range(1, hoja.max_column + 1):
        celda = hoja.cell(row=fila, column=columna)
        print(fila, columna, celda.value)

columna = hoja["A"]
fila = hoja["1"]

for celda in columna:
    print(celda.value)

for celda in fila:
    print(celda.value)

hoja.append([1, 2, 3])
print(hoja.rows)
hoja.delete_cols(1, 1) # hoja.delete_cols(desde_donde, hasta_donde)

wb.save("output.xlsx")